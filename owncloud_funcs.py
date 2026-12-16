"""مولّد تلقائياً — مكتبة owncloud لـ APL.

مكتبة owncloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية owncloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OWNCLOUD_FUNCS = {
    "ونكلاود_ونكلاود_HTTP_ريسبونس_خطأ": "owncloud.owncloud.HTTPResponseError",
    "ونكلاود_ونكلاود_OCS_ريسبونس_خطأ": "owncloud.owncloud.OCSResponseError",
    "ونكلاود_ونكلاود_OCS_ريسبونس_خطأ_جلب_ريساورك_بودي": "owncloud.owncloud.OCSResponseError.get_resource_body",
    "ونكلاود_ونكلاود_بوبليك_شار": "owncloud.owncloud.PublicShare",
    "ونكلاود_ونكلاود_ريسبونس_خطأ": "owncloud.owncloud.ResponseError",
    "ونكلاود_ونكلاود_ريسبونس_خطأ_جلب_ريساورك_بودي": "owncloud.owncloud.ResponseError.get_resource_body",
    "ونكلاود_ونكلاود_شار_معلومات": "owncloud.owncloud.ShareInfo",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_اسم": "owncloud.owncloud.ShareInfo.get_name",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_بيرميسيونس": "owncloud.owncloud.ShareInfo.get_permissions",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_توكين": "owncloud.owncloud.ShareInfo.get_token",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_ديسبلينام_ونير": "owncloud.owncloud.ShareInfo.get_displayname_owner",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_شار_نوع": "owncloud.owncloud.ShareInfo.get_share_type",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_شار_وقت": "owncloud.owncloud.ShareInfo.get_share_time",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_شار_ويث": "owncloud.owncloud.ShareInfo.get_share_with",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_شار_ويث_ديسبلينام": "owncloud.owncloud.ShareInfo.get_share_with_displayname",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_لينك": "owncloud.owncloud.ShareInfo.get_link",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_مسار": "owncloud.owncloud.ShareInfo.get_path",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_ويد_ونير": "owncloud.owncloud.ShareInfo.get_uid_owner",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_يد": "owncloud.owncloud.ShareInfo.get_id",
    "ونكلاود_ونكلاود_شار_معلومات_جلب_يكسبيراتيون": "owncloud.owncloud.ShareInfo.get_expiration",
    "ونكلاود_ونكلاود_كلينت": "owncloud.owncloud.Client",
    "ونكلاود_ونكلاود_كلينت_أسقط_ملف": "owncloud.owncloud.Client.drop_file",
    "ونكلاود_ونكلاود_كلينت_أضف_وسير_إلى_جمّع": "owncloud.owncloud.Client.add_user_to_group",
    "ونكلاود_ونكلاود_كلينت_أضف_وسير_إلى_سوبادمين_جمّع": "owncloud.owncloud.Client.add_user_to_subadmin_group",
    "ونكلاود_ونكلاود_كلينت_إنشاء_جمّع": "owncloud.owncloud.Client.create_group",
    "ونكلاود_ونكلاود_كلينت_إنشاء_وسير": "owncloud.owncloud.Client.create_user",
    "ونكلاود_ونكلاود_كلينت_احذف": "owncloud.owncloud.Client.delete",
    "ونكلاود_ونكلاود_كلينت_احذف_اتريبوت": "owncloud.owncloud.Client.delete_attribute",
    "ونكلاود_ونكلاود_كلينت_احذف_جمّع": "owncloud.owncloud.Client.delete_group",
    "ونكلاود_ونكلاود_كلينت_احذف_شار": "owncloud.owncloud.Client.delete_share",
    "ونكلاود_ونكلاود_كلينت_احذف_وسير": "owncloud.owncloud.Client.delete_user",
    "ونكلاود_ونكلاود_كلينت_احذف_وسير_فروم_جمّع": "owncloud.owncloud.Client.remove_user_from_group",
    "ونكلاود_ونكلاود_كلينت_اكسيبت_ريموت_شار": "owncloud.owncloud.Client.accept_remote_share",
    "ونكلاود_ونكلاود_كلينت_انسخ": "owncloud.owncloud.Client.copy",
    "ونكلاود_ونكلاود_كلينت_انون_لوجين": "owncloud.owncloud.Client.anon_login",
    "ونكلاود_ونكلاود_كلينت_بوت_ديريكتوري": "owncloud.owncloud.Client.put_directory",
    "ونكلاود_ونكلاود_كلينت_بوت_ملف": "owncloud.owncloud.Client.put_file",
    "ونكلاود_ونكلاود_كلينت_بوت_ملف_كونتينتس": "owncloud.owncloud.Client.put_file_contents",
    "ونكلاود_ونكلاود_كلينت_جلب_إعداد": "owncloud.owncloud.Client.get_config",
    "ونكلاود_ونكلاود_كلينت_جلب_ابس": "owncloud.owncloud.Client.get_apps",
    "ونكلاود_ونكلاود_كلينت_جلب_اتريبوت": "owncloud.owncloud.Client.get_attribute",
    "ونكلاود_ونكلاود_كلينت_جلب_جراوبس": "owncloud.owncloud.Client.get_groups",
    "ونكلاود_ونكلاود_كلينت_جلب_جمّع_ميمبيرس": "owncloud.owncloud.Client.get_group_members",
    "ونكلاود_ونكلاود_كلينت_جلب_ديريكتوري_اس_اضمم": "owncloud.owncloud.Client.get_directory_as_zip",
    "ونكلاود_ونكلاود_كلينت_جلب_شار": "owncloud.owncloud.Client.get_share",
    "ونكلاود_ونكلاود_كلينت_جلب_شاريس": "owncloud.owncloud.Client.get_shares",
    "ونكلاود_ونكلاود_كلينت_جلب_فيرسيون": "owncloud.owncloud.Client.get_version",
    "ونكلاود_ونكلاود_كلينت_جلب_كابابيليتيس": "owncloud.owncloud.Client.get_capabilities",
    "ونكلاود_ونكلاود_كلينت_جلب_ملف": "owncloud.owncloud.Client.get_file",
    "ونكلاود_ونكلاود_كلينت_جلب_ملف_كونتينتس": "owncloud.owncloud.Client.get_file_contents",
    "ونكلاود_ونكلاود_كلينت_جلب_وسير": "owncloud.owncloud.Client.get_user",
    "ونكلاود_ونكلاود_كلينت_جلب_وسير_جراوبس": "owncloud.owncloud.Client.get_user_groups",
    "ونكلاود_ونكلاود_كلينت_جلب_وسير_سوبادمين_جراوبس": "owncloud.owncloud.Client.get_user_subadmin_groups",
    "ونكلاود_ونكلاود_كلينت_جلب_وسيرس": "owncloud.owncloud.Client.get_users",
    "ونكلاود_ونكلاود_كلينت_جمّع_يكسيستس": "owncloud.owncloud.Client.group_exists",
    "ونكلاود_ونكلاود_كلينت_حدّث_شار": "owncloud.owncloud.Client.update_share",
    "ونكلاود_ونكلاود_كلينت_ديسابل_اب": "owncloud.owncloud.Client.disable_app",
    "ونكلاود_ونكلاود_كلينت_ديكلين_ريموت_شار": "owncloud.owncloud.Client.decline_remote_share",
    "ونكلاود_ونكلاود_كلينت_سيرتش_وسيرس": "owncloud.owncloud.Client.search_users",
    "ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_جمّع": "owncloud.owncloud.Client.share_file_with_group",
    "ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_لينك": "owncloud.owncloud.Client.share_file_with_link",
    "ونكلاود_ونكلاود_كلينت_شار_ملف_ويث_وسير": "owncloud.owncloud.Client.share_file_with_user",
    "ونكلاود_ونكلاود_كلينت_ضبط_اتريبوت": "owncloud.owncloud.Client.set_attribute",
    "ونكلاود_ونكلاود_كلينت_ضبط_وسير_اتريبوت": "owncloud.owncloud.Client.set_user_attribute",
    "ونكلاود_ونكلاود_كلينت_فروم_بوبليك_لينك": "owncloud.owncloud.Client.from_public_link",
    "ونكلاود_ونكلاود_كلينت_قائمة": "owncloud.owncloud.Client.list",
    "ونكلاود_ونكلاود_كلينت_قائمة_افتح_ريموت_شار": "owncloud.owncloud.Client.list_open_remote_share",
    "ونكلاود_ونكلاود_كلينت_لوجاوت": "owncloud.owncloud.Client.logout",
    "ونكلاود_ونكلاود_كلينت_لوجين": "owncloud.owncloud.Client.login",
    "ونكلاود_ونكلاود_كلينت_ماك_وكس_ريكويست": "owncloud.owncloud.Client.make_ocs_request",
    "ونكلاود_ونكلاود_كلينت_مكدير": "owncloud.owncloud.Client.mkdir",
    "ونكلاود_ونكلاود_كلينت_ملف_معلومات": "owncloud.owncloud.Client.file_info",
    "ونكلاود_ونكلاود_كلينت_موف": "owncloud.owncloud.Client.move",
    "ونكلاود_ونكلاود_كلينت_هل_شاريد": "owncloud.owncloud.Client.is_shared",
    "ونكلاود_ونكلاود_كلينت_وسير_هل_ين_جمّع": "owncloud.owncloud.Client.user_is_in_group",
    "ونكلاود_ونكلاود_كلينت_وسير_هل_ين_سوبادمين_جمّع": "owncloud.owncloud.Client.user_is_in_subadmin_group",
    "ونكلاود_ونكلاود_كلينت_وسير_يكسيستس": "owncloud.owncloud.Client.user_exists",
    "ونكلاود_ونكلاود_كلينت_ينابل_اب": "owncloud.owncloud.Client.enable_app",
    "ونكلاود_ونكلاود_ملف_معلومات": "owncloud.owncloud.FileInfo",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_آخر_موديفيد": "owncloud.owncloud.FileInfo.get_last_modified",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_اسم": "owncloud.owncloud.FileInfo.get_name",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_حجم": "owncloud.owncloud.FileInfo.get_size",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_كونتينت_نوع": "owncloud.owncloud.FileInfo.get_content_type",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_مسار": "owncloud.owncloud.FileInfo.get_path",
    "ونكلاود_ونكلاود_ملف_معلومات_جلب_يتاج": "owncloud.owncloud.FileInfo.get_etag",
    "ونكلاود_ونكلاود_ملف_معلومات_هل_دير": "owncloud.owncloud.FileInfo.is_dir",
}

OWNCLOUD_CONSTS = {
    "ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_GROUP": "owncloud.owncloud.Client.OCS_SHARE_TYPE_GROUP",
    "ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_LINK": "owncloud.owncloud.Client.OCS_SHARE_TYPE_LINK",
    "ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_USER": "owncloud.owncloud.Client.OCS_SHARE_TYPE_USER",
    "ونكلاود_ونكلاود_كلينت_OCS_SHARE_TYPE_ريموت": "owncloud.owncloud.Client.OCS_SHARE_TYPE_REMOTE",
    "ونكلاود_ونكلاود_كلينت_OCS_باسيباث": "owncloud.owncloud.Client.OCS_BASEPATH",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_ALL": "owncloud.owncloud.Client.OCS_PERMISSION_ALL",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_READ": "owncloud.owncloud.Client.OCS_PERMISSION_READ",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_SHARE": "owncloud.owncloud.Client.OCS_PERMISSION_SHARE",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_إنشاء": "owncloud.owncloud.Client.OCS_PERMISSION_CREATE",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_احذف": "owncloud.owncloud.Client.OCS_PERMISSION_DELETE",
    "ونكلاود_ونكلاود_كلينت_OCS_بيرميسيون_حدّث": "owncloud.owncloud.Client.OCS_PERMISSION_UPDATE",
    "ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_CLOUD": "owncloud.owncloud.Client.OCS_SERVICE_CLOUD",
    "ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_SHARE": "owncloud.owncloud.Client.OCS_SERVICE_SHARE",
    "ونكلاود_ونكلاود_كلينت_OCS_سيرفيك_بريفاتيداتا": "owncloud.owncloud.Client.OCS_SERVICE_PRIVATEDATA",
}

IMPORT_MODULES = ['owncloud', 'owncloud.owncloud']
IMPORT_CHECK = r"(?<![\w.])(?:owncloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OWNCLOUD_HELP = [
    "# owncloud - مكتبة owncloud للغة APL",
]

_OWNCLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _owncloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OWNCLOUD_CONSTS:
        return OWNCLOUD_CONSTS[word]
    if word in OWNCLOUD_FUNCS:
        return OWNCLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OWNCLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OWNCLOUD_TOKEN.sub(_owncloud_replace, text)
