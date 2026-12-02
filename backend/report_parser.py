import io
import logging
import os
import re
import shutil
from typing import Any, Dict, List, Optional, Tuple
from pypdf import PdfReader
from PIL import Image

logger = logging.getLogger("healthmate.report_parser")

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

try:
    import pypdfium2 as pdfium
except ImportError:
    pdfium = None

try:
    import pytesseract
except ImportError:
    pytesseract = None

try:
    from rapidocr_onnxruntime import RapidOCR
except ImportError:
    RapidOCR = None

_rapid_ocr_engine = None

try:
    from .knowledge_base import LAB_REFERENCE_RANGES
    from .gemini_service import generate_report_explanation
    from .i18n_backend import (
        REPORT_DISCLAIMER_I18N,
        REPORT_NOTES_I18N,
        REPORT_SUMMARY_TEMPLATES,
        REPORT_TEST_STATUS_EXPLANATIONS,
        normalize_lang,
    )
except ImportError:
    from knowledge_base import LAB_REFERENCE_RANGES
    from gemini_service import generate_report_explanation
    from i18n_backend import (
        REPORT_DISCLAIMER_I18N,
        REPORT_NOTES_I18N,
        REPORT_SUMMARY_TEMPLATES,
        REPORT_TEST_STATUS_EXPLANATIONS,
        normalize_lang,
    )

REPORT_DISCLAIMER = (
    "This automated report summary is for educational understanding only and does NOT replace "
    "a licensed doctor's or pathologist's clinical evaluation. Always review your full lab report with your physician."
)

MAX_PDF_PAGES = 12
MIN_TEXT_CHARS_PER_PAGE = 20

UNIT_REGEX = re.compile(
    r"^(g/d[lL]|mg/d[lL]|mg/[lL]|u/[lL]|U/[lL]|IU/[lL]|mIU/[lL]|uIU/m[lL]|µIU/m[lL]|"
    r"ng/m[lL]|pg/m[lL]|mEq/[lL]|mmol/[lL]|%|cells/[µu]?[lL]|/[µu]?[lL]|/cumm|/mm3|"
    r"x?10\^?[36]/[µu]?[lL]|lakhs?(?:/[µu]?[lL]|/cumm)?|million/[µu]?[lL]|"
    r"m[lL]/min(?:/1\.73\s*m[²2])?)",
    flags=re.IGNORECASE,
)


def _find_tesseract_cmd() -> Optional[str]:
    env_cmd = os.getenv("TESSERACT_CMD", "").strip()
    if env_cmd and os.path.isfile(env_cmd):
        return env_cmd
    which_cmd = shutil.which("tesseract")
    if which_cmd:
        return which_cmd
    candidates = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        os.path.join(os.getenv("LOCALAPPDATA", ""), "Programs", "Tesseract-OCR", "tesseract.exe"),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def _get_rapid_ocr():
    global _rapid_ocr_engine
    if _rapid_ocr_engine is None and RapidOCR is not None:
        _rapid_ocr_engine = RapidOCR()
    return _rapid_ocr_engine


def _preprocess_pil_for_ocr(img: Image.Image) -> Image.Image:
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    # Gently upscale small images so thin lab fonts are easier for OCR
    if img.width < 900 and img.width > 0:
        scale = min(2.0, 900.0 / img.width)
        new_size = (int(img.width * scale), int(img.height * scale))
        img = img.resize(new_size, Image.Resampling.LANCZOS)
    return img


def _check_image_blur(img: Image.Image) -> Tuple[bool, Optional[float]]:
    """Return (is_blurry, laplacian_variance) using OpenCV if available."""
    if cv2 is None or np is None:
        return False, None
    try:
        gray = np.array(img.convert("L"))
        variance = float(cv2.Laplacian(gray, cv2.CV_64F).var())
        # Blank/uniform white images have variance near 0; very low variance (< 45) indicates blur or blankness
        return variance < 45.0, round(variance, 1)
    except Exception:
        return False, None


def _ocr_pil_image(img: Image.Image) -> Tuple[str, Optional[str]]:
    """Run OCR on a PIL image using Tesseract OCR if available, otherwise RapidOCR."""
    prepared = _preprocess_pil_for_ocr(img)

    # 1. Try Tesseract OCR if binary + pytesseract are installed
    if pytesseract is not None:
        tesseract_cmd = _find_tesseract_cmd()
        if tesseract_cmd:
            try:
                pytesseract.pytesseract.tesseract_cmd = tesseract_cmd
                text = pytesseract.image_to_string(prepared) or ""
                return text.strip(), "Tesseract OCR"
            except Exception as err:
                logger.warning("Tesseract OCR failed; trying RapidOCR fallback: %s", err)

    # 2. Try RapidOCR (self-contained ONNX OCR engine)
    if RapidOCR is not None:
        try:
            engine = _get_rapid_ocr()
            if engine is not None:
                buf = io.BytesIO()
                prepared.save(buf, format="PNG")
                result, _ = engine(buf.getvalue())
                if result:
                    lines = [item[1] for item in result if len(item) >= 2 and item[1]]
                    return "\n".join(lines).strip(), "RapidOCR"
                return "", "RapidOCR"
        except Exception as err:
            logger.warning("RapidOCR failed on image: %s", err)

    return "", None


def _extract_pdf_pages_with_ocr(file_bytes: bytes) -> Tuple[str, Dict[str, Any]]:
    """
    Extract text from normal, scanned, or hybrid multi-page PDFs.
    - Uses pypdf for pages with embedded text layers.
    - Renders image-only/scanned pages via pypdfium2 and processes them with OCR.
    Raises ValueError if the PDF is corrupted or encrypted/unreadable.
    """
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception as exc:
                raise ValueError(
                    "This PDF is password-protected and cannot be read automatically. "
                    "Please upload an unlocked PDF or enter key lab values in the optional notes box."
                ) from exc
        total_pages = len(reader.pages)
        if total_pages == 0:
            raise ValueError("This PDF contains no readable pages.")
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(
            "This PDF appears corrupted or unreadable. Please upload a valid PDF or enter key lab values in the optional notes box."
        ) from exc

    pages_to_scan = min(total_pages, MAX_PDF_PAGES)
    extracted_chunks: List[str] = []
    text_page_count = 0
    ocr_page_count = 0
    ocr_engines_used: List[str] = []
    ocr_unavailable_pages = 0

    pdfium_doc = None
    try:
        for page_idx in range(pages_to_scan):
            page_text = ""
            try:
                page_text = (reader.pages[page_idx].extract_text() or "").strip()
            except Exception:
                page_text = ""

            non_ws_len = len(re.sub(r"\s+", "", page_text))
            if non_ws_len >= MIN_TEXT_CHARS_PER_PAGE:
                extracted_chunks.append(page_text)
                text_page_count += 1
                continue

            # Scanned or image-only page -> render with pypdfium2 and run OCR
            if pdfium is not None:
                try:
                    if pdfium_doc is None:
                        pdfium_doc = pdfium.PdfDocument(file_bytes)
                    page_obj = pdfium_doc[page_idx]
                    bitmap = page_obj.render(scale=2.0)
                    pil_img = bitmap.to_pil()
                    ocr_txt, engine_name = _ocr_pil_image(pil_img)
                    if engine_name:
                        if engine_name not in ocr_engines_used:
                            ocr_engines_used.append(engine_name)
                        ocr_page_count += 1
                        if ocr_txt:
                            extracted_chunks.append(ocr_txt)
                    else:
                        ocr_unavailable_pages += 1
                except Exception as err:
                    logger.warning("Failed to render/OCR PDF page %d: %s", page_idx + 1, err)
                    ocr_unavailable_pages += 1
            else:
                ocr_unavailable_pages += 1
    finally:
        if pdfium_doc is not None:
            try:
                pdfium_doc.close()
            except Exception:
                pass

    meta = {
        "total_pages": total_pages,
        "pages_processed": pages_to_scan,
        "text_pages": text_page_count,
        "ocr_pages": ocr_page_count,
        "ocr_engines": ocr_engines_used,
        "ocr_unavailable_pages": ocr_unavailable_pages,
        "truncated": total_pages > MAX_PDF_PAGES,
    }
    return "\n".join(extracted_chunks).strip(), meta


def _inspect_and_ocr_image(file_bytes: bytes) -> Tuple[str, Dict[str, Any]]:
    """Validate an uploaded JPG/JPEG/PNG image, check blur, and extract text via OCR."""
    try:
        img = Image.open(io.BytesIO(file_bytes))
        img.load()
    except Exception as exc:
        raise ValueError(
            "This image appears corrupted or unreadable. Please upload a valid JPG or PNG, "
            "or enter key lab values in the optional notes box."
        ) from exc

    is_blurry, sharpness = _check_image_blur(img)
    ocr_text, engine_name = _ocr_pil_image(img)
    meta = {
        "width": img.width,
        "height": img.height,
        "format": img.format or "IMAGE",
        "is_blurry": is_blurry,
        "sharpness": sharpness,
        "ocr_engine": engine_name,
    }
    return ocr_text, meta


def _matches_any_known_test(line: str) -> bool:
    low = line.lower()
    for spec in LAB_REFERENCE_RANGES:
        for pat in spec["patterns"]:
            if re.search(pat, low, flags=re.IGNORECASE):
                return True
    return False


def _extract_value_unit_range(window: str) -> Tuple[Optional[float], Optional[str], Optional[Tuple[float, float, str]]]:
    """
    Extract (numeric_value, detected_unit, printed_range_tuple) from a local text window
    immediately following a matched lab test name.
    Never invents numbers or ranges.
    """
    # Strip leading punctuation/separators like :, -, =, whitespace
    cleaned = re.sub(r"^[\s:=\-\|]+", "", window)
    m_val = re.match(r"(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)", cleaned)
    if not m_val:
        # Allow short label filler (e.g., "(Result)" or "Level") before the first numeric token on the same line
        m_val = re.search(r"(?:^|[:=\-\s])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)", cleaned[:45])
    if not m_val:
        return None, None, None

    raw_num = m_val.group(1).replace(",", "")
    try:
        val = float(raw_num)
    except ValueError:
        return None, None, None

    after_val = cleaned[m_val.end() :].lstrip()
    detected_unit = None
    m_unit = UNIT_REGEX.match(after_val)
    if m_unit:
        detected_unit = m_unit.group(1)
        after_unit = after_val[m_unit.end() :]
    else:
        after_unit = after_val

    # Check if the report explicitly printed a reference range on the same line (e.g. "12.0 - 16.0" or "Ref: 70-99")
    printed_range = None
    m_range = re.search(
        r"(?:ref(?:erence)?\.?\s*(?:range)?\s*[:\-]?\s*|\(\s*|\s+)(\d+(?:\.\d+)?)\s*(?:-|–|—|to)\s*(\d+(?:\.\d+)?)",
        after_unit[:60],
        flags=re.IGNORECASE,
    )
    if m_range:
        try:
            r_low = float(m_range.group(1))
            r_high = float(m_range.group(2))
            if r_low < r_high:
                unit_suffix = f" {detected_unit}" if detected_unit else ""
                printed_range = (r_low, r_high, f"{r_low:g} – {r_high:g}{unit_suffix} (from report)")
        except ValueError:
            printed_range = None

    return val, detected_unit, printed_range


def parse_lab_values_from_text(text: str) -> List[Dict[str, Any]]:
    """
    Parse laboratory test values from text/OCR output line-by-line (supporting both same-line
    and split-column OCR lines) and evaluate against printed or standard clinical reference ranges.
    Never invents missing values or reference ranges.
    """
    results: List[Dict[str, Any]] = []
    if not text or not text.strip():
        return results

    raw_lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    seen_keys = set()

    for idx, line in enumerate(raw_lines):
        line_low = line.lower()
        for spec in LAB_REFERENCE_RANGES:
            if spec["key"] in seen_keys:
                continue

            matched_end = None
            for pat in spec["patterns"]:
                m = re.search(pat, line_low, flags=re.IGNORECASE)
                if m:
                    matched_end = m.end()
                    break
            if matched_end is None:
                continue

            # 1. Try extracting from the remainder of the SAME line first (prevents cross-line bleed)
            tail = line[matched_end:]
            val, detected_unit, printed_range = _extract_value_unit_range(tail)

            # 2. If OCR split test name and value across adjacent lines, check next line ONLY if it isn't another test
            if val is None and idx + 1 < len(raw_lines):
                next_line = raw_lines[idx + 1]
                if not _matches_any_known_test(next_line):
                    val, detected_unit, printed_range = _extract_value_unit_range(next_line)
                    # Check if printed range appeared on line idx + 2
                    if val is not None and printed_range is None and idx + 2 < len(raw_lines):
                        third_line = raw_lines[idx + 2]
                        if not _matches_any_known_test(third_line):
                            _, _, third_range = _extract_value_unit_range("0 " + third_line)
                            if third_range:
                                printed_range = third_range

            if val is None:
                continue

            display_val = f"{val:g}"
            eval_val = val
            unit = detected_unit or spec["unit"]

            # Normalize Platelets & WBC scaling when printed in lakhs or thousands (x10^3)
            if spec["key"] == "platelets":
                if val < 20:
                    eval_val = val * 100000
                    display_val = f"{val:g} lakhs ({int(eval_val):,})"
                    unit = "/µL"
                elif val < 1000:
                    eval_val = val * 1000
                    display_val = f"{val:g} x10³/µL ({int(eval_val):,})"
                    unit = "/µL"
                else:
                    display_val = f"{int(val):,}"
                    unit = detected_unit or "/µL"
            elif spec["key"] == "wbc":
                if val < 100:
                    eval_val = val * 1000
                    display_val = f"{val:g} x10³/µL ({int(eval_val):,})"
                    unit = "cells/µL"
                else:
                    display_val = f"{int(val):,}"
                    unit = detected_unit or "cells/µL"

            # Prefer explicit printed reference range from the report when compatible in scale
            if printed_range is not None:
                p_low, p_high, p_str = printed_range
                # Ensure printed range shares the same order of magnitude as eval_val (e.g., not unscaled 150-450 vs 180000)
                if (p_high >= eval_val * 0.1 and p_low <= eval_val * 10) or (p_low <= val <= p_high):
                    low, high, range_str = p_low, p_high, p_str
                    borderline_high = None
                    compare_val = val if (spec["key"] in {"platelets", "wbc"} and p_high < 1000) else eval_val
                else:
                    low, high, range_str = spec["low"], spec["high"], spec["range_str"]
                    borderline_high = spec.get("borderline_high")
                    compare_val = eval_val
            else:
                low, high, range_str = spec["low"], spec["high"], spec["range_str"]
                borderline_high = spec.get("borderline_high")
                compare_val = eval_val

            if low is None or high is None:
                status = "Unavailable"
                explanation = "Reference range not available; please review this result with your doctor."
            elif compare_val < low:
                status = "Low"
                explanation = spec["low_exp"]
            elif borderline_high is not None and high < compare_val <= borderline_high:
                status = "Borderline"
                explanation = spec.get("borderline_exp", spec["high_exp"])
            elif compare_val > (borderline_high if borderline_high is not None else high):
                status = "High"
                explanation = spec["high_exp"]
            else:
                status = "Normal"
                explanation = spec["normal_exp"]

            results.append(
                {
                    "name": spec["name"],
                    "observed_value": display_val,
                    "unit": unit,
                    "reference_range": range_str,
                    "status": status,
                    "explanation": explanation,
                }
            )
            seen_keys.add(spec["key"])

    return results


def analyze_medical_report(
    filename: str,
    content_type: str,
    file_bytes: bytes,
    manual_text: Optional[str] = None,
    language: str = "en",
) -> Dict[str, Any]:
    lang = normalize_lang(language)
    ext = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
    is_pdf = "pdf" in (content_type or "").lower() or ext == "pdf"
    file_type = "PDF" if is_pdf else (ext.upper() if ext in {"jpg", "jpeg", "png"} else "IMAGE")

    extracted_text = ""
    extraction_notes = None
    pages_processed = 1

    if is_pdf:
        extracted_text, pdf_meta = _extract_pdf_pages_with_ocr(file_bytes)
        pages_processed = pdf_meta["pages_processed"]
        detail_bits = []
        if pdf_meta["text_pages"] > 0:
            detail_bits.append(f"{pdf_meta['text_pages']} pypdf")
        if pdf_meta["ocr_pages"] > 0:
            engines = "/".join(pdf_meta["ocr_engines"]) or "OCR"
            detail_bits.append(f"{pdf_meta['ocr_pages']} {engines}")
        if pdf_meta["ocr_unavailable_pages"] > 0:
            detail_bits.append(f"{pdf_meta['ocr_unavailable_pages']} OCR unavailable")
        details_str = ", ".join(detail_bits) if detail_bits else "PDF"
        extraction_notes = REPORT_NOTES_I18N["pdf_processed"][lang].format(
            pages=pages_processed,
            details=details_str,
        )
        if not extracted_text:
            extraction_notes = f"{extraction_notes} {REPORT_NOTES_I18N['pdf_no_text'][lang]}"
    else:
        extracted_text, img_meta = _inspect_and_ocr_image(file_bytes)
        dim_str = f"{img_meta.get('width')}×{img_meta.get('height')}px" if img_meta.get("width") else "image"
        engine = img_meta.get("ocr_engine")
        blur_note = REPORT_NOTES_I18N["img_blur"][lang] if img_meta.get("is_blurry") else ""
        if engine and extracted_text:
            extraction_notes = REPORT_NOTES_I18N["img_ocr_ok"][lang].format(
                file_type=file_type, dim=dim_str, engine=engine, blur=blur_note
            )
        elif engine:
            extraction_notes = REPORT_NOTES_I18N["img_ocr_empty"][lang].format(
                file_type=file_type, dim=dim_str, engine=engine, blur=blur_note
            )
        else:
            extraction_notes = REPORT_NOTES_I18N["pdf_no_text"][lang]

    combined_text = "\n".join(filter(None, [extracted_text, manual_text or ""])).strip()
    tests = parse_lab_values_from_text(combined_text)
    if lang != "en":
        for t in tests:
            loc_exp = REPORT_TEST_STATUS_EXPLANATIONS.get(t["status"], {}).get(lang)
            if loc_exp:
                t["explanation"] = loc_exp
    abnormal = [t for t in tests if t["status"] in {"High", "Low", "Borderline"}]

    # Privacy-safe Gemini plain-language explanation in requested language (only anonymized extracted markers)
    ai_explanation = generate_report_explanation(tests, abnormal, language=lang) if tests else None
    disclaimer = REPORT_DISCLAIMER_I18N.get(lang, REPORT_DISCLAIMER)

    pages_part = f", {pages_processed}p" if is_pdf else ""
    key_findings: List[str] = []
    if tests:
        if abnormal:
            names = ", ".join(f"{t['name']} ({t['status']})" for t in abnormal)
            key_findings.append(
                REPORT_NOTES_I18N["finding_abnormal"][lang].format(count=len(abnormal), names=names)
            )
            extracted_summary = REPORT_SUMMARY_TEMPLATES["with_abnormal"][lang].format(
                filename=filename,
                file_type=file_type,
                pages_part=pages_part,
                total=len(tests),
                abnormal=len(abnormal),
            )
        else:
            key_findings.append(REPORT_NOTES_I18N["finding_all_normal"][lang])
            extracted_summary = REPORT_SUMMARY_TEMPLATES["all_normal"][lang].format(
                filename=filename,
                file_type=file_type,
                pages_part=pages_part,
                total=len(tests),
            )
        key_findings.append(REPORT_NOTES_I18N["finding_total"][lang].format(total=len(tests)))
    else:
        if combined_text:
            extracted_summary = REPORT_SUMMARY_TEMPLATES["text_no_markers"][lang].format(
                filename=filename,
                file_type=file_type,
            )
            key_findings.append(REPORT_NOTES_I18N["finding_no_markers"][lang])
        else:
            extracted_summary = REPORT_SUMMARY_TEMPLATES["no_text"][lang].format(
                filename=filename,
                file_type=file_type,
            )
            key_findings.append(REPORT_NOTES_I18N["finding_no_text"][lang])

    return {
        "filename": filename,
        "file_type": file_type,
        "extracted_summary": extracted_summary,
        "ai_explanation": ai_explanation,
        "pages_processed": pages_processed,
        "tests": tests,
        "abnormal_values": abnormal,
        "key_findings": key_findings,
        "extraction_notes": extraction_notes,
        "disclaimer": disclaimer,
    }
