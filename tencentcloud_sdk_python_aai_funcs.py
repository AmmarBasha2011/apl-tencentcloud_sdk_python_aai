"""مولّد تلقائياً — مكتبة tencentcloud_sdk_python_aai لـ APL.

مكتبة tencentcloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tencentcloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TENCENTCLOUD_SDK_PYTHON_AAI_FUNCS = {
    "تينسينتكلاود_اي_ف_20180522_اي_كلينت_اي_كلينت": "tencentcloud.aai.v20180522.aai_client.AaiClient",
    "تينسينتكلاود_اي_ف_20180522_اي_كلينت_اي_كلينت_تشات": "tencentcloud.aai.v20180522.aai_client.AaiClient.Chat",
    "تينسينتكلاود_اي_ف_20180522_اي_كلينت_اي_كلينت_سيمولتانياوس_ينتيربريتينج": "tencentcloud.aai.v20180522.aai_client.AaiClient.SimultaneousInterpreting",
    "تينسينتكلاود_اي_ف_20180522_اي_كلينت_اي_كلينت_سينتينك_ريكوجنيتيون": "tencentcloud.aai.v20180522.aai_client.AaiClient.SentenceRecognition",
    "تينسينتكلاود_اي_ف_20180522_اي_كلينت_اي_كلينت_نص_إلى_فويك": "tencentcloud.aai.v20180522.aai_client.AaiClient.TextToVoice",
    "تينسينتكلاود_اي_ف_20180522_موديلس_تشات_ريسبونس": "tencentcloud.aai.v20180522.models.ChatResponse",
    "تينسينتكلاود_اي_ف_20180522_موديلس_تشات_ريكويست": "tencentcloud.aai.v20180522.models.ChatRequest",
    "تينسينتكلاود_اي_ف_20180522_موديلس_سيمولتانياوس_ينتيربريتينج_ريسبونس": "tencentcloud.aai.v20180522.models.SimultaneousInterpretingResponse",
    "تينسينتكلاود_اي_ف_20180522_موديلس_سيمولتانياوس_ينتيربريتينج_ريكويست": "tencentcloud.aai.v20180522.models.SimultaneousInterpretingRequest",
    "تينسينتكلاود_اي_ف_20180522_موديلس_سينتينك_ريكوجنيتيون_ريسبونس": "tencentcloud.aai.v20180522.models.SentenceRecognitionResponse",
    "تينسينتكلاود_اي_ف_20180522_موديلس_سينتينك_ريكوجنيتيون_ريكويست": "tencentcloud.aai.v20180522.models.SentenceRecognitionRequest",
    "تينسينتكلاود_اي_ف_20180522_موديلس_نص_إلى_فويك_ريسبونس": "tencentcloud.aai.v20180522.models.TextToVoiceResponse",
    "تينسينتكلاود_اي_ف_20180522_موديلس_نص_إلى_فويك_ريكويست": "tencentcloud.aai.v20180522.models.TextToVoiceRequest",
    "تينسينتكلاود_فمس_ف_20200902_فمس_كلينت_فمس_كلينت": "tencentcloud.vms.v20200902.vms_client.VmsClient",
    "تينسينتكلاود_فمس_ف_20200902_فمس_كلينت_فمس_كلينت_سيند_تس_فويك": "tencentcloud.vms.v20200902.vms_client.VmsClient.SendTtsVoice",
    "تينسينتكلاود_فمس_ف_20200902_فمس_كلينت_فمس_كلينت_سيند_كود_فويك": "tencentcloud.vms.v20200902.vms_client.VmsClient.SendCodeVoice",
    "تينسينتكلاود_فمس_ف_20200902_موديلس_سيند_تس_فويك_ريسبونس": "tencentcloud.vms.v20200902.models.SendTtsVoiceResponse",
    "تينسينتكلاود_فمس_ف_20200902_موديلس_سيند_تس_فويك_ريكويست": "tencentcloud.vms.v20200902.models.SendTtsVoiceRequest",
    "تينسينتكلاود_فمس_ف_20200902_موديلس_سيند_ستاتوس": "tencentcloud.vms.v20200902.models.SendStatus",
    "تينسينتكلاود_فمس_ف_20200902_موديلس_سيند_كود_فويك_ريسبونس": "tencentcloud.vms.v20200902.models.SendCodeVoiceResponse",
    "تينسينتكلاود_فمس_ف_20200902_موديلس_سيند_كود_فويك_ريكويست": "tencentcloud.vms.v20200902.models.SendCodeVoiceRequest",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير": "tencentcloud.common.retry_async.StandardRetryer",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_باكوف": "tencentcloud.common.retry_async.StandardRetryer.backoff",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_سيند_ريكويست": "tencentcloud.common.retry_async.StandardRetryer.send_request",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_شاولد_إعادة_محاولة": "tencentcloud.common.retry_async.StandardRetryer.should_retry",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_ستاندارد_ريترير_عند_إعادة_محاولة": "tencentcloud.common.retry_async.StandardRetryer.on_retry",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_نوب_ريترير": "tencentcloud.common.retry_async.NoopRetryer",
    "تينسينتكلاود_كومون_إعادة_محاولة_اسينك_نوب_ريترير_سيند_ريكويست": "tencentcloud.common.retry_async.NoopRetryer.send_request",
    "تينسينتكلاود_كومون_إعادة_محاولة_ستاندارد_ريترير": "tencentcloud.common.retry.StandardRetryer",
    "تينسينتكلاود_كومون_إعادة_محاولة_ستاندارد_ريترير_باكوف": "tencentcloud.common.retry.StandardRetryer.backoff",
    "تينسينتكلاود_كومون_إعادة_محاولة_ستاندارد_ريترير_سيند_ريكويست": "tencentcloud.common.retry.StandardRetryer.send_request",
    "تينسينتكلاود_كومون_إعادة_محاولة_ستاندارد_ريترير_شاولد_إعادة_محاولة": "tencentcloud.common.retry.StandardRetryer.should_retry",
    "تينسينتكلاود_كومون_إعادة_محاولة_ستاندارد_ريترير_عند_إعادة_محاولة": "tencentcloud.common.retry.StandardRetryer.on_retry",
    "تينسينتكلاود_كومون_إعادة_محاولة_نوب_ريترير": "tencentcloud.common.retry.NoopRetryer",
    "تينسينتكلاود_كومون_إعادة_محاولة_نوب_ريترير_سيند_ريكويست": "tencentcloud.common.retry.NoopRetryer.send_request",
    "تينسينتكلاود_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException",
    "تينسينتكلاود_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_ريكويست_يد": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_request_id",
    "تينسينتكلاود_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_كود": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_code",
    "تينسينتكلاود_كومون_استثناء_تينسينت_كلاود_سدك_استثناء_تينسينت_كلاود_SDK_استثناء_جلب_ميساج": "tencentcloud.common.exception.tencent_cloud_sdk_exception.TencentCloudSDKException.get_message",
    "تينسينتكلاود_كومون_بروفيل_كلينت_بروفيل_ريجيون_بريكير_بروفيل": "tencentcloud.common.profile.client_profile.RegionBreakerProfile",
    "تينسينتكلاود_كومون_بروفيل_كلينت_بروفيل_ريجيون_بريكير_بروفيل_تشيك_يندبوينت": "tencentcloud.common.profile.client_profile.RegionBreakerProfile.check_endpoint",
    "تينسينتكلاود_كومون_بروفيل_كلينت_بروفيل_كلينت_بروفيل": "tencentcloud.common.profile.client_profile.ClientProfile",
    "تينسينتكلاود_كومون_بروفيل_هتب_بروفيل_هتب_بروفيل": "tencentcloud.common.profile.http_profile.HttpProfile",
    "تينسينتكلاود_كومون_سيجن_سيجن": "tencentcloud.common.sign.Sign",
    "تينسينتكلاود_كومون_سيجن_سيجن_سيجن": "tencentcloud.common.sign.Sign.sign",
    "تينسينتكلاود_كومون_سيجن_سيجن_سيجن_تك_3": "tencentcloud.common.sign.Sign.sign_tc3",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير": "tencentcloud.common.circuit_breaker.CircuitBreaker",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_إلى_جديد_جينيراتيون": "tencentcloud.common.circuit_breaker.CircuitBreaker.to_new_generation",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_بعد_ريكويستس": "tencentcloud.common.circuit_breaker.CircuitBreaker.after_requests",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_ريدي_إلى_افتح": "tencentcloud.common.circuit_breaker.CircuitBreaker.ready_to_open",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_سويتش_حالة": "tencentcloud.common.circuit_breaker.CircuitBreaker.switch_state",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_عند_سوكسيس": "tencentcloud.common.circuit_breaker.CircuitBreaker.on_success",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_عند_فيلور": "tencentcloud.common.circuit_breaker.CircuitBreaker.on_failure",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_قبل_ريكويستس": "tencentcloud.common.circuit_breaker.CircuitBreaker.before_requests",
    "تينسينتكلاود_كومون_سيركويت_بريكير_سيركويت_بريكير_كورينت_حالة": "tencentcloud.common.circuit_breaker.CircuitBreaker.current_state",
    "تينسينتكلاود_كومون_سيركويت_بريكير_كاونتير": "tencentcloud.common.circuit_breaker.Counter",
    "تينسينتكلاود_كومون_سيركويت_بريكير_كاونتير_امسح": "tencentcloud.common.circuit_breaker.Counter.clear",
    "تينسينتكلاود_كومون_سيركويت_بريكير_كاونتير_جلب_فيلور_معدل": "tencentcloud.common.circuit_breaker.Counter.get_failure_rate",
    "تينسينتكلاود_كومون_سيركويت_بريكير_كاونتير_عند_سوكسيس": "tencentcloud.common.circuit_breaker.Counter.on_success",
    "تينسينتكلاود_كومون_سيركويت_بريكير_كاونتير_عند_فيلور": "tencentcloud.common.circuit_breaker.Counter.on_failure",
    "تينسينتكلاود_كومون_كريدينتيال_CVM_رول_كريدينتيال": "tencentcloud.common.credential.CVMRoleCredential",
    "تينسينتكلاود_كومون_كريدينتيال_CVM_رول_كريدينتيال_جلب_رول_اسم": "tencentcloud.common.credential.CVMRoleCredential.get_role_name",
    "تينسينتكلاود_كومون_كريدينتيال_CVM_رول_كريدينتيال_جلب_كريدينتيال": "tencentcloud.common.credential.CVMRoleCredential.get_credential",
    "تينسينتكلاود_كومون_كريدينتيال_CVM_رول_كريدينتيال_جلب_كريدينتيال_معلومات": "tencentcloud.common.credential.CVMRoleCredential.get_credential_info",
    "تينسينتكلاود_كومون_كريدينتيال_CVM_رول_كريدينتيال_حدّث_كريدينتيال": "tencentcloud.common.credential.CVMRoleCredential.update_credential",
    "تينسينتكلاود_كومون_كريدينتيال_OIDC_رول_ارن_كريدينتيال": "tencentcloud.common.credential.OIDCRoleArnCredential",
    "تينسينتكلاود_كومون_كريدينتيال_OIDC_رول_ارن_كريدينتيال_جلب_كريدينتيال_معلومات": "tencentcloud.common.credential.OIDCRoleArnCredential.get_credential_info",
    "تينسينتكلاود_كومون_كريدينتيال_OIDC_رول_ارن_كريدينتيال_ريفريش": "tencentcloud.common.credential.OIDCRoleArnCredential.refresh",
    "تينسينتكلاود_كومون_كريدينتيال_STS_اسوم_رول_كريدينتيال": "tencentcloud.common.credential.STSAssumeRoleCredential",
    "تينسينتكلاود_كومون_كريدينتيال_STS_اسوم_رول_كريدينتيال_جلب_ستس_تمب_رول_ارن": "tencentcloud.common.credential.STSAssumeRoleCredential.get_sts_tmp_role_arn",
    "تينسينتكلاود_كومون_كريدينتيال_STS_اسوم_رول_كريدينتيال_جلب_كريدينتيال_معلومات": "tencentcloud.common.credential.STSAssumeRoleCredential.get_credential_info",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_تك_OIDC_رول_ارن_بروفيدير": "tencentcloud.common.credential.DefaultTkeOIDCRoleArnProvider",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_تك_OIDC_رول_ارن_بروفيدير_جلب_كريدينتيال": "tencentcloud.common.credential.DefaultTkeOIDCRoleArnProvider.get_credential",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_تك_OIDC_رول_ارن_بروفيدير_جلب_كريدينتيالس": "tencentcloud.common.credential.DefaultTkeOIDCRoleArnProvider.get_credentials",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_كريدينتيال_بروفيدير": "tencentcloud.common.credential.DefaultCredentialProvider",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_كريدينتيال_بروفيدير_جلب_كريدينتيال": "tencentcloud.common.credential.DefaultCredentialProvider.get_credential",
    "تينسينتكلاود_كومون_كريدينتيال_افتراضي_كريدينتيال_بروفيدير_جلب_كريدينتيالس": "tencentcloud.common.credential.DefaultCredentialProvider.get_credentials",
    "تينسينتكلاود_كومون_كريدينتيال_بروفيل_كريدينتيال": "tencentcloud.common.credential.ProfileCredential",
    "تينسينتكلاود_كومون_كريدينتيال_بروفيل_كريدينتيال_جلب_كريدينتيال": "tencentcloud.common.credential.ProfileCredential.get_credential",
    "تينسينتكلاود_كومون_كريدينتيال_كريدينتيال": "tencentcloud.common.credential.Credential",
    "تينسينتكلاود_كومون_كريدينتيال_كريدينتيال_جلب_كريدينتيال_معلومات": "tencentcloud.common.credential.Credential.get_credential_info",
    "تينسينتكلاود_كومون_كريدينتيال_ينفيرونمينت_فاريابل_كريدينتيال": "tencentcloud.common.credential.EnvironmentVariableCredential",
    "تينسينتكلاود_كومون_كريدينتيال_ينفيرونمينت_فاريابل_كريدينتيال_جلب_كريدينتيال": "tencentcloud.common.credential.EnvironmentVariableCredential.get_credential",
    "تينسينتكلاود_كومون_كومون_كلينت_اسينك_كومون_كلينت": "tencentcloud.common.common_client_async.CommonClient",
    "تينسينتكلاود_كومون_كومون_كلينت_كومون_كلينت": "tencentcloud.common.common_client.CommonClient",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_ريكويست_سلسلة": "tencentcloud.common.abstract_client_async.RequestChain",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_ريكويست_سلسلة_أضف_ينتيرسيبتور": "tencentcloud.common.abstract_client_async.RequestChain.add_interceptor",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_ريكويست_سلسلة_بروسيد": "tencentcloud.common.abstract_client_async.RequestChain.proceed",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت": "tencentcloud.common.abstract_client_async.AbstractClient",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_أغلق": "tencentcloud.common.abstract_client_async.AbstractClient.close",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_استدعاء_اند_ديسيرياليز": "tencentcloud.common.abstract_client_async.AbstractClient.call_and_deserialize",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_ضبط_افتراضي_لوجير": "tencentcloud.common.abstract_client_async.AbstractClient.set_default_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_ضبط_تدفق_لوجير": "tencentcloud.common.abstract_client_async.AbstractClient.set_stream_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_ضبط_ملف_لوجير": "tencentcloud.common.abstract_client_async.AbstractClient.set_file_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت": "tencentcloud.common.abstract_client.AbstractClient",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_استدعاء": "tencentcloud.common.abstract_client.AbstractClient.call",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_استدعاء_جسون": "tencentcloud.common.abstract_client.AbstractClient.call_json",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_استدعاء_س": "tencentcloud.common.abstract_client.AbstractClient.call_sse",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_استدعاء_وكتيت_تدفق": "tencentcloud.common.abstract_client.AbstractClient.call_octet_stream",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_استدعاء_ويث_ريجيون_بريكير": "tencentcloud.common.abstract_client.AbstractClient.call_with_region_breaker",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_ضبط_افتراضي_لوجير": "tencentcloud.common.abstract_client.AbstractClient.set_default_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_ضبط_تدفق_لوجير": "tencentcloud.common.abstract_client.AbstractClient.set_stream_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_ضبط_ملف_لوجير": "tencentcloud.common.abstract_client.AbstractClient.set_file_logger",
    "تينسينتكلاود_كومون_مجرد_كلينت_يمبتي_هاندلير": "tencentcloud.common.abstract_client.EmptyHandler",
    "تينسينتكلاود_كومون_مجرد_كلينت_يمبتي_هاندلير_يميت": "tencentcloud.common.abstract_client.EmptyHandler.emit",
    "تينسينتكلاود_كومون_مجرد_موديل_مجرد_موديل": "tencentcloud.common.abstract_model.AbstractModel",
    "تينسينتكلاود_كومون_مجرد_موديل_مجرد_موديل_إلى_جسون_نص": "tencentcloud.common.abstract_model.AbstractModel.to_json_string",
    "تينسينتكلاود_كومون_مجرد_موديل_مجرد_موديل_فروم_جسون_نص": "tencentcloud.common.abstract_model.AbstractModel.from_json_string",
    "تينسينتكلاود_كومون_هتب_بر_كون_HTTPS_بر_كون_بول": "tencentcloud.common.http.pre_conn.HTTPSPreConnPool",
    "تينسينتكلاود_كومون_هتب_بر_كون_HTTP_بر_كون_بول": "tencentcloud.common.http.pre_conn.HTTPPreConnPool",
    "تينسينتكلاود_كومون_هتب_بر_كون_بر_كون_ادابتير": "tencentcloud.common.http.pre_conn.PreConnAdapter",
    "تينسينتكلاود_كومون_هتب_بر_كون_بر_كون_ادابتير_ينيت_بولماناجير": "tencentcloud.common.http.pre_conn.PreConnAdapter.init_poolmanager",
    "تينسينتكلاود_كومون_هتب_بر_كون_بر_كون_بول_ماناجير": "tencentcloud.common.http.pre_conn.PreConnPoolManager",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست": "tencentcloud.common.http.request.ApiRequest",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست_سيند_ريكويست": "tencentcloud.common.http.request.ApiRequest.send_request",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_ديبوج": "tencentcloud.common.http.request.ApiRequest.set_debug",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_ريق_مهلة": "tencentcloud.common.http.request.ApiRequest.set_req_timeout",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست_ضبط_كيب_اليف": "tencentcloud.common.http.request.ApiRequest.set_keep_alive",
    "تينسينتكلاود_كومون_هتب_ريكويست_ابي_ريكويست_هل_كيب_اليف": "tencentcloud.common.http.request.ApiRequest.is_keep_alive",
    "تينسينتكلاود_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير": "tencentcloud.common.http.request_async.ResponsePrettyFormatter",
    "تينسينتكلاود_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير_استر": "tencentcloud.common.http.request_async.ResponsePrettyFormatter.astr",
    "تينسينتكلاود_كومون_هتب_ريكويست_اسينك_ريسبونس_بريتي_فورماتير_نص_فير": "tencentcloud.common.http.request_async.ResponsePrettyFormatter.str_ver",
    "تينسينتكلاود_كومون_هتب_ريكويست_اسينك_ريكويست_بريتي_فورماتير": "tencentcloud.common.http.request_async.RequestPrettyFormatter",
    "تينسينتكلاود_كومون_هتب_ريكويست_بروكسي_كونيكتيون": "tencentcloud.common.http.request.ProxyConnection",
    "تينسينتكلاود_كومون_هتب_ريكويست_بروكسي_كونيكتيون_ريكويست": "tencentcloud.common.http.request.ProxyConnection.request",
    "تينسينتكلاود_كومون_هتب_ريكويست_ريسبونس_بريتي_فورماتير": "tencentcloud.common.http.request.ResponsePrettyFormatter",
    "تينسينتكلاود_كومون_هتب_ريكويست_ريسبونس_بريتي_فورماتير_نص_فير": "tencentcloud.common.http.request.ResponsePrettyFormatter.str_ver",
    "تينسينتكلاود_كومون_هتب_ريكويست_ريكويست_ينتيرنال": "tencentcloud.common.http.request.RequestInternal",
}

TENCENTCLOUD_SDK_PYTHON_AAI_CONSTS = {
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_فيليدوبيراتيون_سيرفيسيسولات": "tencentcloud.aai.v20180522.errorcodes.FAILEDOPERATION_SERVICEISOLATE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_فيليدوبيراتيون_وسيرنوتريجيستيريد": "tencentcloud.aai.v20180522.errorcodes.FAILEDOPERATION_USERNOTREGISTERED",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_فيليدوبيراتيون_وسيرهاسنوفرياماونت": "tencentcloud.aai.v20180522.errorcodes.FAILEDOPERATION_USERHASNOFREEAMOUNT",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ونسوبورتيدوبيراتيون_تيكستولونج": "tencentcloud.aai.v20180522.errorcodes.UNSUPPORTEDOPERATION_TEXTTOOLONG",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_تيكستكونفيرتفيليد": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_TEXTCONVERTFAILED",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورترانسلات": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORTRANSLATE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورجيتراوت": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORGETROUTE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يروردونفيل": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORDOWNFILE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورفيلنيوبريكويست": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORFAILNEWPREQUEST",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورفيلوريتيتودب": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORFAILWRITETODB",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورفيليكانوتوبين": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORFILECANNOTOPEN",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يروركريتيلوج": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORCREATELOG",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يروركونفيجور": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORCONFIGURE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يرورماكيلوجباث": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORMAKELOGPATH",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينتيرناليرور_يروريكوجنيز": "tencentcloud.aai.v20180522.errorcodes.INTERNALERROR_ERRORRECOGNIZE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يروربارامسميسينج": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORPARAMSMISSING",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يروربارسيكويست": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORPARSEQUEST",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يرورتشاتوسير": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORCHATUSER",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يرورتشاتيكست": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORCHATTEXT",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يروركونتينتلينجث": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORCONTENTLENGTH",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتير_يرورنوبوديداتا": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETER_ERRORNOBODYDATA",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_ابيدنوتريجيستيريد": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_APPIDNOTREGISTERED",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدابيد": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDAPPID",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدبروجيكتيد": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDPROJECTID",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدتارجيتلانجواج": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDTARGETLANGUAGE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدريكويستيد": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDREQUESTID",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدساورسيتيب": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDSOURCETYPE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدساورسيلانجواج": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDSOURCELANGUAGE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدسوبسيرفيسيتيب": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDSUBSERVICETYPE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدفويسيداتا": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDVOICEDATA",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدفويسيفورمات": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDVOICEFORMAT",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدكلينتيب": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDCLIENTIP",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدوبينترانسلات": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDOPENTRANSLATE",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدورل": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDURL",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدوسيراوديوكي": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDUSERAUDIOKEY",
    "تينسينتكلاود_اي_ف_20180522_يروركوديس_ينفاليدباراميتيرفالوي_يرورينفاليدينجسيرفيك": "tencentcloud.aai.v20180522.errorcodes.INVALIDPARAMETERVALUE_ERRORINVALIDENGSERVICE",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_اكسيسوبستريمتيمياوت": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_ACCESSUPSTREAMTIMEOUT",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_باراميتيرسوثيريرور": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_PARAMETERSOTHERERROR",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_تيمبلاتينكوريكتورونابروفيد": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_TEMPLATEINCORRECTORUNAPPROVED",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_جسونبارسيفيل": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_JSONPARSEFAIL",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_فونينومبيرونابليدوريكسبيريد": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_PHONENUMBERUNAPPLIEDOREXPIRED",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_فيلريسولفيباكيت": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_FAILRESOLVEPACKET",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_كونتينسينسيتيفيورد": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_CONTAINSENSITIVEWORD",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_ينسوفيسينتبالانسينفويسيباكاج": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_INSUFFICIENTBALANCEINVOICEPACKAGE",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_ينفاليدباراميتيرس": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_INVALIDPARAMETERS",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_فيليدوبيراتيون_ينفاليدجسونباراميتيرس": "tencentcloud.vms.v20200902.errorcodes.FAILEDOPERATION_INVALIDJSONPARAMETERS",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ليميتيكسيديد_ديليفيريفريكوينسيليميت": "tencentcloud.vms.v20200902.errorcodes.LIMITEXCEEDED_DELIVERYFREQUENCYLIMIT",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_وناوثوريزيدوبيراتيون_سدكابيديسديسابليد": "tencentcloud.vms.v20200902.errorcodes.UNAUTHORIZEDOPERATION_SDKAPPIDISDISABLED",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_وناوثوريزيدوبيراتيون_سيرفيسيسوسبيندويتوريرس": "tencentcloud.vms.v20200902.errorcodes.UNAUTHORIZEDOPERATION_SERVICESUSPENDDUETOARREARS",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_وناوثوريزيدوبيراتيون_فويسيسدكابيدفيريفيفيل": "tencentcloud.vms.v20200902.errorcodes.UNAUTHORIZEDOPERATION_VOICESDKAPPIDVERIFYFAIL",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ونسوبورتيدوبيراتيون": "tencentcloud.vms.v20200902.errorcodes.UNSUPPORTEDOPERATION",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_اكسيسوبستريمتيمياوت": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_ACCESSUPSTREAMTIMEOUT",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_ريستابينتيرفاسينوتيكسيست": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_RESTAPIINTERFACENOTEXIST",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_ريكويستيميكسيبتيون": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_REQUESTTIMEEXCEPTION",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_سوسيندريكفيل": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_SSOSENDRECVFAIL",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_سيجفيريفيكاتيونفيل": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_SIGVERIFICATIONFAIL",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينتيرناليرور_وبستريميرور": "tencentcloud.vms.v20200902.errorcodes.INTERNALERROR_UPSTREAMERROR",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينفاليدباراميتيرفالوي_سدكابيدنوتيكسيست": "tencentcloud.vms.v20200902.errorcodes.INVALIDPARAMETERVALUE_SDKAPPIDNOTEXIST",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينفاليدباراميتيرفالوي_كاليدنومبيرفيريفيفيل": "tencentcloud.vms.v20200902.errorcodes.INVALIDPARAMETERVALUE_CALLEDNUMBERVERIFYFAIL",
    "تينسينتكلاود_فمس_ف_20200902_يروركوديس_ينفاليدباراميتيرفالوي_كونتينتلينجثليميت": "tencentcloud.vms.v20200902.errorcodes.INVALIDPARAMETERVALUE_CONTENTLENGTHLIMIT",
    "تينسينتكلاود_كومون_سيركويت_بريكير_STATE_HALF_OPEN": "tencentcloud.common.circuit_breaker.STATE_HALF_OPEN",
    "تينسينتكلاود_كومون_سيركويت_بريكير_STATE_OPEN": "tencentcloud.common.circuit_breaker.STATE_OPEN",
    "تينسينتكلاود_كومون_سيركويت_بريكير_STATE_كلوسيد": "tencentcloud.common.circuit_breaker.STATE_CLOSED",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_لوجير_NAME": "tencentcloud.common.abstract_client_async.LOGGER_NAME",
    "تينسينتكلاود_كومون_مجرد_كلينت_اسينك_مجرد_كلينت_FMT": "tencentcloud.common.abstract_client_async.AbstractClient.FMT",
    "تينسينتكلاود_كومون_مجرد_كلينت_لوجير_NAME": "tencentcloud.common.abstract_client.LOGGER_NAME",
    "تينسينتكلاود_كومون_مجرد_كلينت_مجرد_كلينت_FMT": "tencentcloud.common.abstract_client.AbstractClient.FMT",
}

IMPORT_MODULES = ['tencentcloud', 'tencentcloud.aai.v20180522.aai_client', 'tencentcloud.aai.v20180522.errorcodes', 'tencentcloud.aai.v20180522.models', 'tencentcloud.common.abstract_client', 'tencentcloud.common.abstract_client_async', 'tencentcloud.common.abstract_model', 'tencentcloud.common.circuit_breaker', 'tencentcloud.common.common_client', 'tencentcloud.common.common_client_async', 'tencentcloud.common.credential', 'tencentcloud.common.exception.tencent_cloud_sdk_exception', 'tencentcloud.common.http.pre_conn', 'tencentcloud.common.http.request', 'tencentcloud.common.http.request_async', 'tencentcloud.common.profile.client_profile', 'tencentcloud.common.profile.http_profile', 'tencentcloud.common.retry', 'tencentcloud.common.retry_async', 'tencentcloud.common.sign', 'tencentcloud.vms.v20200902.errorcodes', 'tencentcloud.vms.v20200902.models', 'tencentcloud.vms.v20200902.vms_client']
IMPORT_CHECK = r"(?<![\w.])(?:tencentcloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TENCENTCLOUD_SDK_PYTHON_AAI_HELP = [
    "# tencentcloud_sdk_python_aai - مكتبة tencentcloud للغة APL",
]

_TENCENTCLOUD_SDK_PYTHON_AAI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tencentcloud_sdk_python_aai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TENCENTCLOUD_SDK_PYTHON_AAI_CONSTS:
        return TENCENTCLOUD_SDK_PYTHON_AAI_CONSTS[word]
    if word in TENCENTCLOUD_SDK_PYTHON_AAI_FUNCS:
        return TENCENTCLOUD_SDK_PYTHON_AAI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TENCENTCLOUD_SDK_PYTHON_AAI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TENCENTCLOUD_SDK_PYTHON_AAI_TOKEN.sub(_tencentcloud_sdk_python_aai_replace, text)
