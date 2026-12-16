# مكتبة owncloud للغة APL

مكتبة owncloud للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `owncloud`.

## التثبيت

```
عمار مكتبة تحميل owncloud
```

أو من داخل مشروعك:

```apl
استورد owncloud
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `owncloud`، فلازم تكون متسطبة:

```
pip install pyocclient
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 86، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونكلاود_ونكلاود_HTTP_ريسبونس_خطأ` | `owncloud.owncloud.HTTPResponseError` | دالة |
| `ونكلاود_ونكلاود_OCS_ريسبونس_خطأ` | `owncloud.owncloud.OCSResponseError` | دالة |
| `ونكلاود_ونكلاود_OCS_ريسبونس_خطأ_جلب_ريساورك_بودي` | `owncloud.owncloud.OCSResponseError.get_resource_body` | دالة |
| `ونكلاود_ونكلاود_بوبليك_شار` | `owncloud.owncloud.PublicShare` | دالة |
| `ونكلاود_ونكلاود_ريسبونس_خطأ` | `owncloud.owncloud.ResponseError` | دالة |
| `ونكلاود_ونكلاود_ريسبونس_خطأ_جلب_ريساورك_بودي` | `owncloud.owncloud.ResponseError.get_resource_body` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات` | `owncloud.owncloud.ShareInfo` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_اسم` | `owncloud.owncloud.ShareInfo.get_name` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_بيرميسيونس` | `owncloud.owncloud.ShareInfo.get_permissions` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_توكين` | `owncloud.owncloud.ShareInfo.get_token` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_ديسبلينام_ونير` | `owncloud.owncloud.ShareInfo.get_displayname_owner` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_شار_نوع` | `owncloud.owncloud.ShareInfo.get_share_type` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_شار_وقت` | `owncloud.owncloud.ShareInfo.get_share_time` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_شار_ويث` | `owncloud.owncloud.ShareInfo.get_share_with` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_شار_ويث_ديسبلينام` | `owncloud.owncloud.ShareInfo.get_share_with_displayname` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_لينك` | `owncloud.owncloud.ShareInfo.get_link` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_مسار` | `owncloud.owncloud.ShareInfo.get_path` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_ويد_ونير` | `owncloud.owncloud.ShareInfo.get_uid_owner` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_يد` | `owncloud.owncloud.ShareInfo.get_id` | دالة |
| `ونكلاود_ونكلاود_شار_معلومات_جلب_يكسبيراتيون` | `owncloud.owncloud.ShareInfo.get_expiration` | دالة |
| `ونكلاود_ونكلاود_كلينت` | `owncloud.owncloud.Client` | دالة |
| `ونكلاود_ونكلاود_كلينت_أسقط_ملف` | `owncloud.owncloud.Client.drop_file` | دالة |
| `ونكلاود_ونكلاود_كلينت_أضف_وسير_إلى_جمّع` | `owncloud.owncloud.Client.add_user_to_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_أضف_وسير_إلى_سوبادمين_جمّع` | `owncloud.owncloud.Client.add_user_to_subadmin_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_إنشاء_جمّع` | `owncloud.owncloud.Client.create_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_إنشاء_وسير` | `owncloud.owncloud.Client.create_user` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف` | `owncloud.owncloud.Client.delete` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف_اتريبوت` | `owncloud.owncloud.Client.delete_attribute` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف_جمّع` | `owncloud.owncloud.Client.delete_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف_شار` | `owncloud.owncloud.Client.delete_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف_وسير` | `owncloud.owncloud.Client.delete_user` | دالة |
| `ونكلاود_ونكلاود_كلينت_احذف_وسير_فروم_جمّع` | `owncloud.owncloud.Client.remove_user_from_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_اكسيبت_ريموت_شار` | `owncloud.owncloud.Client.accept_remote_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_انسخ` | `owncloud.owncloud.Client.copy` | دالة |
| `ونكلاود_ونكلاود_كلينت_انون_لوجين` | `owncloud.owncloud.Client.anon_login` | دالة |
| `ونكلاود_ونكلاود_كلينت_بوت_ديريكتوري` | `owncloud.owncloud.Client.put_directory` | دالة |
| `ونكلاود_ونكلاود_كلينت_بوت_ملف` | `owncloud.owncloud.Client.put_file` | دالة |
| `ونكلاود_ونكلاود_كلينت_بوت_ملف_كونتينتس` | `owncloud.owncloud.Client.put_file_contents` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_إعداد` | `owncloud.owncloud.Client.get_config` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_ابس` | `owncloud.owncloud.Client.get_apps` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_اتريبوت` | `owncloud.owncloud.Client.get_attribute` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_جراوبس` | `owncloud.owncloud.Client.get_groups` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_جمّع_ميمبيرس` | `owncloud.owncloud.Client.get_group_members` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_ديريكتوري_اس_اضمم` | `owncloud.owncloud.Client.get_directory_as_zip` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_شار` | `owncloud.owncloud.Client.get_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_شاريس` | `owncloud.owncloud.Client.get_shares` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_فيرسيون` | `owncloud.owncloud.Client.get_version` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_كابابيليتيس` | `owncloud.owncloud.Client.get_capabilities` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_ملف` | `owncloud.owncloud.Client.get_file` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_ملف_كونتينتس` | `owncloud.owncloud.Client.get_file_contents` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_وسير` | `owncloud.owncloud.Client.get_user` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_وسير_جراوبس` | `owncloud.owncloud.Client.get_user_groups` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_وسير_سوبادمين_جراوبس` | `owncloud.owncloud.Client.get_user_subadmin_groups` | دالة |
| `ونكلاود_ونكلاود_كلينت_جلب_وسيرس` | `owncloud.owncloud.Client.get_users` | دالة |
| `ونكلاود_ونكلاود_كلينت_جمّع_يكسيستس` | `owncloud.owncloud.Client.group_exists` | دالة |
| `ونكلاود_ونكلاود_كلينت_حدّث_شار` | `owncloud.owncloud.Client.update_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_ديسابل_اب` | `owncloud.owncloud.Client.disable_app` | دالة |
| `ونكلاود_ونكلاود_كلينت_ديكلين_ريموت_شار` | `owncloud.owncloud.Client.decline_remote_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_سيرتش_وسيرس` | `owncloud.owncloud.Client.search_users` | دالة |
| `ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_جمّع` | `owncloud.owncloud.Client.share_file_with_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_لينك` | `owncloud.owncloud.Client.share_file_with_link` | دالة |
| `ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_وسير` | `owncloud.owncloud.Client.share_file_with_user` | دالة |
| `ونكلاود_ونكلاود_كلينت_ضبط_اتريبوت` | `owncloud.owncloud.Client.set_attribute` | دالة |
| `ونكلاود_ونكلاود_كلينت_ضبط_وسير_اتريبوت` | `owncloud.owncloud.Client.set_user_attribute` | دالة |
| `ونكلاود_ونكلاود_كلينت_فروم_بوبليك_لينك` | `owncloud.owncloud.Client.from_public_link` | دالة |
| `ونكلاود_ونكلاود_كلينت_قائمة` | `owncloud.owncloud.Client.list` | دالة |
| `ونكلاود_ونكلاود_كلينت_قائمة_افتح_ريموت_شار` | `owncloud.owncloud.Client.list_open_remote_share` | دالة |
| `ونكلاود_ونكلاود_كلينت_لوجاوت` | `owncloud.owncloud.Client.logout` | دالة |
| `ونكلاود_ونكلاود_كلينت_لوجين` | `owncloud.owncloud.Client.login` | دالة |
| `ونكلاود_ونكلاود_كلينت_ماك_وكس_ريكويست` | `owncloud.owncloud.Client.make_ocs_request` | دالة |
| `ونكلاود_ونكلاود_كلينت_مكدير` | `owncloud.owncloud.Client.mkdir` | دالة |
| `ونكلاود_ونكلاود_كلينت_ملف_معلومات` | `owncloud.owncloud.Client.file_info` | دالة |
| `ونكلاود_ونكلاود_كلينت_موف` | `owncloud.owncloud.Client.move` | دالة |
| `ونكلاود_ونكلاود_كلينت_هل_شاريد` | `owncloud.owncloud.Client.is_shared` | دالة |
| `ونكلاود_ونكلاود_كلينت_وسير_هل_ين_جمّع` | `owncloud.owncloud.Client.user_is_in_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_وسير_هل_ين_سوبادمين_جمّع` | `owncloud.owncloud.Client.user_is_in_subadmin_group` | دالة |
| `ونكلاود_ونكلاود_كلينت_وسير_يكسيستس` | `owncloud.owncloud.Client.user_exists` | دالة |
| `ونكلاود_ونكلاود_كلينت_ينابل_اب` | `owncloud.owncloud.Client.enable_app` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات` | `owncloud.owncloud.FileInfo` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_آخر_موديفيد` | `owncloud.owncloud.FileInfo.get_last_modified` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_اسم` | `owncloud.owncloud.FileInfo.get_name` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_حجم` | `owncloud.owncloud.FileInfo.get_size` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_كونتينت_نوع` | `owncloud.owncloud.FileInfo.get_content_type` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_مسار` | `owncloud.owncloud.FileInfo.get_path` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_جلب_يتاج` | `owncloud.owncloud.FileInfo.get_etag` | دالة |
| `ونكلاود_ونكلاود_ملف_معلومات_هل_دير` | `owncloud.owncloud.FileInfo.is_dir` | دالة |
| `ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_GROUP` | `owncloud.owncloud.Client.OCS_SHARE_TYPE_GROUP` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_LINK` | `owncloud.owncloud.Client.OCS_SHARE_TYPE_LINK` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_USER` | `owncloud.owncloud.Client.OCS_SHARE_TYPE_USER` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_ريموت` | `owncloud.owncloud.Client.OCS_SHARE_TYPE_REMOTE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_باسيباث` | `owncloud.owncloud.Client.OCS_BASEPATH` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_ALL` | `owncloud.owncloud.Client.OCS_PERMISSION_ALL` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_READ` | `owncloud.owncloud.Client.OCS_PERMISSION_READ` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_SHARE` | `owncloud.owncloud.Client.OCS_PERMISSION_SHARE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_إنشاء` | `owncloud.owncloud.Client.OCS_PERMISSION_CREATE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_احذف` | `owncloud.owncloud.Client.OCS_PERMISSION_DELETE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_حدّث` | `owncloud.owncloud.Client.OCS_PERMISSION_UPDATE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_CLOUD` | `owncloud.owncloud.Client.OCS_SERVICE_CLOUD` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_SHARE` | `owncloud.owncloud.Client.OCS_SERVICE_SHARE` | ثابت |
| `ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_بريفاتيداتا` | `owncloud.owncloud.Client.OCS_SERVICE_PRIVATEDATA` | ثابت |
