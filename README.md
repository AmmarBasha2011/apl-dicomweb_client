Last updated: 2026-12-06

# مكتبة dicomweb_client للغة APL

مكتبة dicomweb_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dicomweb_client`.

## التثبيت

```
عمار مكتبة تحميل dicomweb_client
```

أو من داخل مشروعك:

```apl
استورد dicomweb_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dicomweb_client`، فلازم تكون متسطبة:

```
pip install dicomweb-client
```

## الكلمات اللي بتضيفها

**97 عنصراً عربياً** (الدوال: 97، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت` | `dicomweb_client.protocol.DICOMClient` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_ستودي` | `dicomweb_client.protocol.DICOMClient.delete_study` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_سيريس` | `dicomweb_client.protocol.DICOMClient.delete_series` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_احذف_ينستانك` | `dicomweb_client.protocol.DICOMClient.delete_instance` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_بولكداتا` | `dicomweb_client.protocol.DICOMClient.iter_bulkdata` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_ستودي` | `dicomweb_client.protocol.DICOMClient.iter_study` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_سيريس` | `dicomweb_client.protocol.DICOMClient.iter_series` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_تكرار_ينستانك_فراميس` | `dicomweb_client.protocol.DICOMClient.iter_instance_frames` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_بولكداتا` | `dicomweb_client.protocol.DICOMClient.retrieve_bulkdata` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ستودي` | `dicomweb_client.protocol.DICOMClient.retrieve_study` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ستودي_ميتاداتا` | `dicomweb_client.protocol.DICOMClient.retrieve_study_metadata` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس` | `dicomweb_client.protocol.DICOMClient.retrieve_series` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس_رينديريد` | `dicomweb_client.protocol.DICOMClient.retrieve_series_rendered` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_سيريس_ميتاداتا` | `dicomweb_client.protocol.DICOMClient.retrieve_series_metadata` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك` | `dicomweb_client.protocol.DICOMClient.retrieve_instance` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_رينديريد` | `dicomweb_client.protocol.DICOMClient.retrieve_instance_rendered` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_فراميس` | `dicomweb_client.protocol.DICOMClient.retrieve_instance_frames` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_فراميس_رينديريد` | `dicomweb_client.protocol.DICOMClient.retrieve_instance_frames_rendered` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ريتريف_ينستانك_ميتاداتا` | `dicomweb_client.protocol.DICOMClient.retrieve_instance_metadata` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_ستور_ينستانسيس` | `dicomweb_client.protocol.DICOMClient.store_instances` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_ستوديس` | `dicomweb_client.protocol.DICOMClient.search_for_studies` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_سيريس` | `dicomweb_client.protocol.DICOMClient.search_for_series` | دالة |
| `ديكومويب_كلينت_بروتوكول_DICOM_كلينت_سيرتش_فور_ينستانسيس` | `dicomweb_client.protocol.DICOMClient.search_for_instances` | دالة |
| `ديكومويب_كلينت_سجل_كونفيجور_تسجيل` | `dicomweb_client.log.configure_logging` | دالة |
| `ديكومويب_كلينت_سيسيون_وتيلس_أضف_سيرتس_إلى_سيسيون` | `dicomweb_client.session_utils.add_certs_to_session` | دالة |
| `ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون` | `dicomweb_client.session_utils.create_session` | دالة |
| `ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_اوث` | `dicomweb_client.session_utils.create_session_from_auth` | دالة |
| `ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_جكب_كريدينتيالس` | `dicomweb_client.session_utils.create_session_from_gcp_credentials` | دالة |
| `ديكومويب_كلينت_سيسيون_وتيلس_إنشاء_سيسيون_فروم_وسير_باس` | `dicomweb_client.session_utils.create_session_from_user_pass` | دالة |
| `ديكومويب_كلينت_كلي_مين` | `dicomweb_client.cli.main` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت` | `dicomweb_client.file.DICOMfileClient` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_ستودي` | `dicomweb_client.file.DICOMfileClient.delete_study` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_سيريس` | `dicomweb_client.file.DICOMfileClient.delete_series` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_احذف_ينستانك` | `dicomweb_client.file.DICOMfileClient.delete_instance` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_بولكداتا` | `dicomweb_client.file.DICOMfileClient.iter_bulkdata` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_ستودي` | `dicomweb_client.file.DICOMfileClient.iter_study` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_سيريس` | `dicomweb_client.file.DICOMfileClient.iter_series` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_تكرار_ينستانك_فراميس` | `dicomweb_client.file.DICOMfileClient.iter_instance_frames` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_بولكداتا` | `dicomweb_client.file.DICOMfileClient.retrieve_bulkdata` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ستودي` | `dicomweb_client.file.DICOMfileClient.retrieve_study` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ستودي_ميتاداتا` | `dicomweb_client.file.DICOMfileClient.retrieve_study_metadata` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس` | `dicomweb_client.file.DICOMfileClient.retrieve_series` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس_رينديريد` | `dicomweb_client.file.DICOMfileClient.retrieve_series_rendered` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_سيريس_ميتاداتا` | `dicomweb_client.file.DICOMfileClient.retrieve_series_metadata` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك` | `dicomweb_client.file.DICOMfileClient.retrieve_instance` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_رينديريد` | `dicomweb_client.file.DICOMfileClient.retrieve_instance_rendered` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_فراميس` | `dicomweb_client.file.DICOMfileClient.retrieve_instance_frames` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_فراميس_رينديريد` | `dicomweb_client.file.DICOMfileClient.retrieve_instance_frames_rendered` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ريتريف_ينستانك_ميتاداتا` | `dicomweb_client.file.DICOMfileClient.retrieve_instance_metadata` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_ستور_ينستانسيس` | `dicomweb_client.file.DICOMfileClient.store_instances` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_ستوديس` | `dicomweb_client.file.DICOMfileClient.search_for_studies` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_سيريس` | `dicomweb_client.file.DICOMfileClient.search_for_series` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_سيرتش_فور_ينستانسيس` | `dicomweb_client.file.DICOMfileClient.search_for_instances` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_لوكوب_تاج` | `dicomweb_client.file.DICOMfileClient.lookup_tag` | دالة |
| `ديكومويب_كلينت_ملف_DICO_مفيل_كلينت_لوكوب_كيورد` | `dicomweb_client.file.DICOMfileClient.lookup_keyword` | دالة |
| `ديكومويب_كلينت_وري_URI` | `dicomweb_client.uri.URI` | دالة |
| `ديكومويب_كلينت_وري_URI_أساس_وري` | `dicomweb_client.uri.URI.base_uri` | دالة |
| `ديكومويب_كلينت_وري_URI_حدّث` | `dicomweb_client.uri.URI.update` | دالة |
| `ديكومويب_كلينت_وري_URI_ستودي_وري` | `dicomweb_client.uri.URI.study_uri` | دالة |
| `ديكومويب_كلينت_وري_URI_سوفيكس` | `dicomweb_client.uri.URISuffix` | دالة |
| `ديكومويب_كلينت_وري_URI_سيريس_وري` | `dicomweb_client.uri.URI.series_uri` | دالة |
| `ديكومويب_كلينت_وري_URI_فرام_وري` | `dicomweb_client.uri.URI.frame_uri` | دالة |
| `ديكومويب_كلينت_وري_URI_فروم_نص` | `dicomweb_client.uri.URI.from_string` | دالة |
| `ديكومويب_كلينت_وري_URI_نوع` | `dicomweb_client.uri.URIType` | دالة |
| `ديكومويب_كلينت_وري_URI_ينستانك_وري` | `dicomweb_client.uri.URI.instance_uri` | دالة |
| `ديكومويب_كلينت_وري_بارس_كويري_باراميتيرس` | `dicomweb_client.uri.parse_query_parameters` | دالة |
| `ديكومويب_كلينت_وري_بويلد_كويري_نص` | `dicomweb_client.uri.build_query_string` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت` | `dicomweb_client.web.DICOMwebClient` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_ستودي` | `dicomweb_client.web.DICOMwebClient.delete_study` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_سيريس` | `dicomweb_client.web.DICOMwebClient.delete_series` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_احذف_ينستانك` | `dicomweb_client.web.DICOMwebClient.delete_instance` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_بولكداتا` | `dicomweb_client.web.DICOMwebClient.iter_bulkdata` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_ستودي` | `dicomweb_client.web.DICOMwebClient.iter_study` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_سيريس` | `dicomweb_client.web.DICOMwebClient.iter_series` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_تكرار_ينستانك_فراميس` | `dicomweb_client.web.DICOMwebClient.iter_instance_frames` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_بولكداتا` | `dicomweb_client.web.DICOMwebClient.retrieve_bulkdata` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ستودي` | `dicomweb_client.web.DICOMwebClient.retrieve_study` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ستودي_ميتاداتا` | `dicomweb_client.web.DICOMwebClient.retrieve_study_metadata` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس` | `dicomweb_client.web.DICOMwebClient.retrieve_series` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس_رينديريد` | `dicomweb_client.web.DICOMwebClient.retrieve_series_rendered` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_سيريس_ميتاداتا` | `dicomweb_client.web.DICOMwebClient.retrieve_series_metadata` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك` | `dicomweb_client.web.DICOMwebClient.retrieve_instance` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_رينديريد` | `dicomweb_client.web.DICOMwebClient.retrieve_instance_rendered` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_فراميس` | `dicomweb_client.web.DICOMwebClient.retrieve_instance_frames` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_فراميس_رينديريد` | `dicomweb_client.web.DICOMwebClient.retrieve_instance_frames_rendered` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ريتريف_ينستانك_ميتاداتا` | `dicomweb_client.web.DICOMwebClient.retrieve_instance_metadata` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ستور_ينستانسيس` | `dicomweb_client.web.DICOMwebClient.store_instances` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_ستوديس` | `dicomweb_client.web.DICOMwebClient.search_for_studies` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_سيريس` | `dicomweb_client.web.DICOMwebClient.search_for_series` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_سيرتش_فور_ينستانسيس` | `dicomweb_client.web.DICOMwebClient.search_for_instances` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ضبط_مقطع_حجم` | `dicomweb_client.web.DICOMwebClient.set_chunk_size` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_ضبط_هتب_إعادة_محاولة_بارامس` | `dicomweb_client.web.DICOMwebClient.set_http_retry_params` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_لوكوب_تاج` | `dicomweb_client.web.DICOMwebClient.lookup_tag` | دالة |
| `ديكومويب_كلينت_ويب_DICO_مويب_كلينت_لوكوب_كيورد` | `dicomweb_client.web.DICOMwebClient.lookup_keyword` | دالة |
| `ديكومويب_كلينت_يكست_جكب_سيسيون_وتيلس_إنشاء_سيسيون_فروم_جكب_كريدينتيالس` | `dicomweb_client.ext.gcp.session_utils.create_session_from_gcp_credentials` | دالة |
| `ديكومويب_كلينت_يكست_جكب_وري_جوجل_كلاود_هيلثكار_URL` | `dicomweb_client.ext.gcp.uri.GoogleCloudHealthcareURL` | دالة |
| `ديكومويب_كلينت_يكست_جكب_وري_جوجل_كلاود_هيلثكار_URL_فروم_نص` | `dicomweb_client.ext.gcp.uri.GoogleCloudHealthcareURL.from_string` | دالة |
