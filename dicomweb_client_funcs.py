"""مولّد تلقائياً — مكتبة dicomweb_client لـ APL.

مكتبة dicomweb_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dicomweb_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DICOMWEB_CLIENT_FUNCS = {
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت": "dicomweb_client.protocol.DICOMClient",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_ستودي": "dicomweb_client.protocol.DICOMClient.delete_study",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_سيريس": "dicomweb_client.protocol.DICOMClient.delete_series",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_ينستانك": "dicomweb_client.protocol.DICOMClient.delete_instance",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_بولكداتا": "dicomweb_client.protocol.DICOMClient.iter_bulkdata",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_ستودي": "dicomweb_client.protocol.DICOMClient.iter_study",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_سيريس": "dicomweb_client.protocol.DICOMClient.iter_series",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_ينستانك_فراميس": "dicomweb_client.protocol.DICOMClient.iter_instance_frames",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_بولكداتا": "dicomweb_client.protocol.DICOMClient.retrieve_bulkdata",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ستودي": "dicomweb_client.protocol.DICOMClient.retrieve_study",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ستودي_ميتاداتا": "dicomweb_client.protocol.DICOMClient.retrieve_study_metadata",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس": "dicomweb_client.protocol.DICOMClient.retrieve_series",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس_رينديريد": "dicomweb_client.protocol.DICOMClient.retrieve_series_rendered",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس_ميتاداتا": "dicomweb_client.protocol.DICOMClient.retrieve_series_metadata",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك": "dicomweb_client.protocol.DICOMClient.retrieve_instance",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_رينديريد": "dicomweb_client.protocol.DICOMClient.retrieve_instance_rendered",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_فراميس": "dicomweb_client.protocol.DICOMClient.retrieve_instance_frames",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_فراميس_رينديريد": "dicomweb_client.protocol.DICOMClient.retrieve_instance_frames_rendered",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_ميتاداتا": "dicomweb_client.protocol.DICOMClient.retrieve_instance_metadata",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ستور_ينستانسيس": "dicomweb_client.protocol.DICOMClient.store_instances",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_ستوديس": "dicomweb_client.protocol.DICOMClient.search_for_studies",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_سيريس": "dicomweb_client.protocol.DICOMClient.search_for_series",
    "ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_ينستانسيس": "dicomweb_client.protocol.DICOMClient.search_for_instances",
    "ديكومويب_كلينت_سجل_كونفيجور_تسجيل": "dicomweb_client.log.configure_logging",
    "ديكومويب_كلينت_سيسيون_وتيلس_أضف_سيرتس_إلى_سيسيون": "dicomweb_client.session_utils.add_certs_to_session",
    "ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون": "dicomweb_client.session_utils.create_session",
    "ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_اوث": "dicomweb_client.session_utils.create_session_from_auth",
    "ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_جكب_كريدينتيالس": "dicomweb_client.session_utils.create_session_from_gcp_credentials",
    "ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_وسير_باس": "dicomweb_client.session_utils.create_session_from_user_pass",
    "ديكومويب_كلينت_كلي_مين": "dicomweb_client.cli.main",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت": "dicomweb_client.file.DICOMfileClient",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_ستودي": "dicomweb_client.file.DICOMfileClient.delete_study",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_سيريس": "dicomweb_client.file.DICOMfileClient.delete_series",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_ينستانك": "dicomweb_client.file.DICOMfileClient.delete_instance",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_بولكداتا": "dicomweb_client.file.DICOMfileClient.iter_bulkdata",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_ستودي": "dicomweb_client.file.DICOMfileClient.iter_study",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_سيريس": "dicomweb_client.file.DICOMfileClient.iter_series",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_ينستانك_فراميس": "dicomweb_client.file.DICOMfileClient.iter_instance_frames",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_بولكداتا": "dicomweb_client.file.DICOMfileClient.retrieve_bulkdata",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ستودي": "dicomweb_client.file.DICOMfileClient.retrieve_study",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ستودي_ميتاداتا": "dicomweb_client.file.DICOMfileClient.retrieve_study_metadata",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس": "dicomweb_client.file.DICOMfileClient.retrieve_series",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس_رينديريد": "dicomweb_client.file.DICOMfileClient.retrieve_series_rendered",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس_ميتاداتا": "dicomweb_client.file.DICOMfileClient.retrieve_series_metadata",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك": "dicomweb_client.file.DICOMfileClient.retrieve_instance",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_رينديريد": "dicomweb_client.file.DICOMfileClient.retrieve_instance_rendered",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_فراميس": "dicomweb_client.file.DICOMfileClient.retrieve_instance_frames",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_فراميس_رينديريد": "dicomweb_client.file.DICOMfileClient.retrieve_instance_frames_rendered",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_ميتاداتا": "dicomweb_client.file.DICOMfileClient.retrieve_instance_metadata",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ستور_ينستانسيس": "dicomweb_client.file.DICOMfileClient.store_instances",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_ستوديس": "dicomweb_client.file.DICOMfileClient.search_for_studies",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_سيريس": "dicomweb_client.file.DICOMfileClient.search_for_series",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_ينستانسيس": "dicomweb_client.file.DICOMfileClient.search_for_instances",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_لوكوب_تاج": "dicomweb_client.file.DICOMfileClient.lookup_tag",
    "ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_لوكوب_كيورد": "dicomweb_client.file.DICOMfileClient.lookup_keyword",
    "ديكومويب_كلينت_وري_URI": "dicomweb_client.uri.URI",
    "ديكومويب_كلينت_وري_URI_أساس_وري": "dicomweb_client.uri.URI.base_uri",
    "ديكومويب_كلينت_وري_URI_حدّث": "dicomweb_client.uri.URI.update",
    "ديكومويب_كلينت_وري_URI_ستودي_وري": "dicomweb_client.uri.URI.study_uri",
    "ديكومويب_كلينت_وري_URI_سوفيكس": "dicomweb_client.uri.URISuffix",
    "ديكومويب_كلينت_وري_URI_سيريس_وري": "dicomweb_client.uri.URI.series_uri",
    "ديكومويب_كلينت_وري_URI_فرام_وري": "dicomweb_client.uri.URI.frame_uri",
    "ديكومويب_كلينت_وري_URI_فروم_نص": "dicomweb_client.uri.URI.from_string",
    "ديكومويب_كلينت_وري_URI_نوع": "dicomweb_client.uri.URIType",
    "ديكومويب_كلينت_وري_URI_ينستانك_وري": "dicomweb_client.uri.URI.instance_uri",
    "ديكومويب_كلينت_وري_بارس_كويري_باراميتيرس": "dicomweb_client.uri.parse_query_parameters",
    "ديكومويب_كلينت_وري_بويلد_كويري_نص": "dicomweb_client.uri.build_query_string",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت": "dicomweb_client.web.DICOMwebClient",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_ستودي": "dicomweb_client.web.DICOMwebClient.delete_study",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_سيريس": "dicomweb_client.web.DICOMwebClient.delete_series",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_ينستانك": "dicomweb_client.web.DICOMwebClient.delete_instance",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_بولكداتا": "dicomweb_client.web.DICOMwebClient.iter_bulkdata",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_ستودي": "dicomweb_client.web.DICOMwebClient.iter_study",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_سيريس": "dicomweb_client.web.DICOMwebClient.iter_series",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_ينستانك_فراميس": "dicomweb_client.web.DICOMwebClient.iter_instance_frames",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_بولكداتا": "dicomweb_client.web.DICOMwebClient.retrieve_bulkdata",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ستودي": "dicomweb_client.web.DICOMwebClient.retrieve_study",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ستودي_ميتاداتا": "dicomweb_client.web.DICOMwebClient.retrieve_study_metadata",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس": "dicomweb_client.web.DICOMwebClient.retrieve_series",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس_رينديريد": "dicomweb_client.web.DICOMwebClient.retrieve_series_rendered",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس_ميتاداتا": "dicomweb_client.web.DICOMwebClient.retrieve_series_metadata",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك": "dicomweb_client.web.DICOMwebClient.retrieve_instance",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_رينديريد": "dicomweb_client.web.DICOMwebClient.retrieve_instance_rendered",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_فراميس": "dicomweb_client.web.DICOMwebClient.retrieve_instance_frames",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_فراميس_رينديريد": "dicomweb_client.web.DICOMwebClient.retrieve_instance_frames_rendered",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_ميتاداتا": "dicomweb_client.web.DICOMwebClient.retrieve_instance_metadata",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ستور_ينستانسيس": "dicomweb_client.web.DICOMwebClient.store_instances",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_ستوديس": "dicomweb_client.web.DICOMwebClient.search_for_studies",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_سيريس": "dicomweb_client.web.DICOMwebClient.search_for_series",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_ينستانسيس": "dicomweb_client.web.DICOMwebClient.search_for_instances",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ضبط_مقطع_حجم": "dicomweb_client.web.DICOMwebClient.set_chunk_size",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ضبط_هتب_إعادة_محاولة_بارامس": "dicomweb_client.web.DICOMwebClient.set_http_retry_params",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_لوكوب_تاج": "dicomweb_client.web.DICOMwebClient.lookup_tag",
    "ديكومويب_كلينت_ويب_DICO_مويب_كلينت_لوكوب_كيورد": "dicomweb_client.web.DICOMwebClient.lookup_keyword",
    "ديكومويب_كلينت_يكست_جكب_سيسيون_وتيلس_إنشاء_سيسيون_فروم_جكب_كريدينتيالس": "dicomweb_client.ext.gcp.session_utils.create_session_from_gcp_credentials",
    "ديكومويب_كلينت_يكست_جكب_وري_جوجل_كلاود_هيلثكار_URL": "dicomweb_client.ext.gcp.uri.GoogleCloudHealthcareURL",
    "ديكومويب_كلينت_يكست_جكب_وري_جوجل_كلاود_هيلثكار_URL_فروم_نص": "dicomweb_client.ext.gcp.uri.GoogleCloudHealthcareURL.from_string",
}

DICOMWEB_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['dicomweb_client', 'dicomweb_client.cli', 'dicomweb_client.ext.gcp.session_utils', 'dicomweb_client.ext.gcp.uri', 'dicomweb_client.file', 'dicomweb_client.log', 'dicomweb_client.protocol', 'dicomweb_client.session_utils', 'dicomweb_client.uri', 'dicomweb_client.web']
IMPORT_CHECK = r"(?<![\w.])(?:dicomweb_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DICOMWEB_CLIENT_HELP = [
    "# dicomweb_client - مكتبة dicomweb_client للغة APL",
]

_DICOMWEB_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dicomweb_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DICOMWEB_CLIENT_CONSTS:
        return DICOMWEB_CLIENT_CONSTS[word]
    if word in DICOMWEB_CLIENT_FUNCS:
        return DICOMWEB_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DICOMWEB_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DICOMWEB_CLIENT_TOKEN.sub(_dicomweb_client_replace, text)
