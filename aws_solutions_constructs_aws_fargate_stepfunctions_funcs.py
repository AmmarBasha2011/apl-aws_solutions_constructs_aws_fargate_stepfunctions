"""مولّد تلقائياً — مكتبة aws_solutions_constructs_aws_fargate_stepfunctions لـ APL.

مكتبة aws_solutions_constructs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aws_solutions_constructs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_FUNCS = {
    "اوس_سولوتيونس_كونستروكتس_اوس_فارجات_ستيبفونكتيونس_فارجات_إلى_ستيبفونكتيونس": "aws_solutions_constructs.aws_fargate_stepfunctions.FargateToStepfunctions",
    "اوس_سولوتيونس_كونستروكتس_اوس_فارجات_ستيبفونكتيونس_فارجات_إلى_ستيبفونكتيونس_بروبس": "aws_solutions_constructs.aws_fargate_stepfunctions.FargateToStepfunctionsProps",
    "اوس_سولوتيونس_كونستروكتس_كور_S_3_بروبس": "aws_solutions_constructs.core.S3Props",
    "اوس_سولوتيونس_كونستروكتس_كور_S_3_وك_وريجين": "aws_solutions_constructs.core.S3OacOrigin",
    "اوس_سولوتيونس_كونستروكتس_كور_S_3_وك_وريجين_بروبس": "aws_solutions_constructs.core.S3OacOriginProps",
    "اوس_سولوتيونس_كونستروكتس_كور_S_3_وك_وريجين_بيند": "aws_solutions_constructs.core.S3OacOrigin.bind",
    "اوس_سولوتيونس_كونستروكتس_كور_أضف_بروكسي_ميثود_إلى_ابي_ريساورك_ينبوت_بارامس": "aws_solutions_constructs.core.AddProxyMethodToApiResourceInputParams",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_تارجيت_ريسبونس": "aws_solutions_constructs.core.CreateTargetResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_ساورك_ريسبونس": "aws_solutions_constructs.core.CreateSourceResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_سبيك_ريست_ابي_ريسبونس": "aws_solutions_constructs.core.CreateSpecRestApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_فارجات_سيرفيك_بروبس": "aws_solutions_constructs.core.CreateFargateServiceProps",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_فارجات_سيرفيك_ريسبونس": "aws_solutions_constructs.core.CreateFargateServiceResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_تسجيل_بوكيت_ريسبونس": "aws_solutions_constructs.core.CreateCloudFrontLoggingBucketResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_تسجيل_بوكيت_ريكويست": "aws_solutions_constructs.core.CreateCloudFrontLoggingBucketRequest",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_ديستريبوتيون_فور_S_3_بروبس": "aws_solutions_constructs.core.CreateCloudFrontDistributionForS3Props",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_ديستريبوتيون_فور_S_3_ريسبونس": "aws_solutions_constructs.core.CreateCloudFrontDistributionForS3Response",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_وي_ديستريبوتيون_فور_S_3_بروبس": "aws_solutions_constructs.core.CreateCloudFrontOaiDistributionForS3Props",
    "اوس_سولوتيونس_كونستروكتس_كور_إنشاء_كلاود_فرونت_وي_ديستريبوتيون_فور_S_3_ريسبونس": "aws_solutions_constructs.core.CreateCloudFrontOaiDistributionForS3Response",
    "اوس_سولوتيونس_كونستروكتس_كور_ابي_بروبس": "aws_solutions_constructs.core.ApiProps",
    "اوس_سولوتيونس_كونستروكتس_كور_افتح_سيرتش_بروبس": "aws_solutions_constructs.core.OpenSearchProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بوكيت_ديتيلس": "aws_solutions_constructs.core.BucketDetails",
    "اوس_سولوتيونس_كونستروكتس_كور_بولي_بروبس": "aws_solutions_constructs.core.PollyProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بولي_بوكيت_ديتيلس": "aws_solutions_constructs.core.PollyBucketDetails",
    "اوس_سولوتيونس_كونستروكتس_كور_بولي_كونفيجوراتيون": "aws_solutions_constructs.core.PollyConfiguration",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_S_3_بوكيت_بروبس": "aws_solutions_constructs.core.BuildS3BucketProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_S_3_بوكيت_ريسبونس": "aws_solutions_constructs.core.BuildS3BucketResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_افتح_سيرتش_بروبس": "aws_solutions_constructs.core.BuildOpenSearchProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_افتح_سيرتش_ريسبونس": "aws_solutions_constructs.core.BuildOpenSearchResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_بيبيس_بروبس": "aws_solutions_constructs.core.BuildPipesProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_بيبيس_ريسبونس": "aws_solutions_constructs.core.BuildPipesResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_توبيك_بروبس": "aws_solutions_constructs.core.BuildTopicProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_توبيك_ريسبونس": "aws_solutions_constructs.core.BuildTopicResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_جلوي_جوب_بروبس": "aws_solutions_constructs.core.BuildGlueJobProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_جلوي_جوب_ريسبونس": "aws_solutions_constructs.core.BuildGlueJobResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_حالة_ماتشين_ريسبونس": "aws_solutions_constructs.core.BuildStateMachineResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_حالة_ماسين_بروبس": "aws_solutions_constructs.core.BuildStateMacineProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ديد_ليتير_كويوي_بروبس": "aws_solutions_constructs.core.BuildDeadLetterQueueProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_دينامو_DB_تابل_بروبس": "aws_solutions_constructs.core.BuildDynamoDBTableProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_دينامو_DB_تابل_ريسبونس": "aws_solutions_constructs.core.BuildDynamoDBTableResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_دينامو_DB_تابل_ويث_تدفق_بروبس": "aws_solutions_constructs.core.BuildDynamoDBTableWithStreamProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_دينامو_DB_تابل_ويث_تدفق_ريسبونس": "aws_solutions_constructs.core.BuildDynamoDBTableWithStreamResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ساجيماكير_نوتيبوك_بروبس": "aws_solutions_constructs.core.BuildSagemakerNotebookProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ساجيماكير_نوتيبوك_ريسبونس": "aws_solutions_constructs.core.BuildSagemakerNotebookResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ساجيماكير_يندبوينت_بروبس": "aws_solutions_constructs.core.BuildSagemakerEndpointProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ساجيماكير_يندبوينت_ريسبونس": "aws_solutions_constructs.core.BuildSagemakerEndpointResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_فبك_بروبس": "aws_solutions_constructs.core.BuildVpcProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_كويوي_بروبس": "aws_solutions_constructs.core.BuildQueueProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_كويوي_ريسبونس": "aws_solutions_constructs.core.BuildQueueResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_كيندرا_فهرس_بروبس": "aws_solutions_constructs.core.BuildKendraIndexProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_كينيسيس_اناليتيكس_اب_بروبس": "aws_solutions_constructs.core.BuildKinesisAnalyticsAppProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_كينيسيس_تدفق_بروبس": "aws_solutions_constructs.core.BuildKinesisStreamProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_لامبدا_فونكتيون_بروبس": "aws_solutions_constructs.core.BuildLambdaFunctionProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ويب_سوكيت_ابي_بروبس": "aws_solutions_constructs.core.BuildWebSocketApiProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ويب_سوكيت_كويوي_ابي_ريسبونس": "aws_solutions_constructs.core.BuildWebSocketQueueApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ويب_سوكيت_كويوي_ابي_ريكويست": "aws_solutions_constructs.core.BuildWebSocketQueueApiRequest",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ويباكل_بروبس": "aws_solutions_constructs.core.BuildWebaclProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_يفينت_بوس_بروبس": "aws_solutions_constructs.core.BuildEventBusProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_يلاستيك_سيرتش_بروبس": "aws_solutions_constructs.core.BuildElasticSearchProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_يلاستيك_سيرتش_ريسبونس": "aws_solutions_constructs.core.BuildElasticSearchResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ينفيرينك_بروفيل_بروبس": "aws_solutions_constructs.core.BuildInferenceProfileProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بويلد_ينفيرينك_بروفيل_ريبونس": "aws_solutions_constructs.core.BuildInferenceProfileReponse",
    "اوس_سولوتيونس_كونستروكتس_كور_بيبيس_بروبس": "aws_solutions_constructs.core.PipesProps",
    "اوس_سولوتيونس_كونستروكتس_كور_بيبيس_سجل_ليفيل": "aws_solutions_constructs.core.PipesLogLevel",
    "اوس_سولوتيونس_كونستروكتس_كور_بيدروك_ينفيرينك_بروبس": "aws_solutions_constructs.core.BedrockInferenceProps",
    "اوس_سولوتيونس_كونستروكتس_كور_ترانسلات_بروبس": "aws_solutions_constructs.core.TranslateProps",
    "اوس_سولوتيونس_كونستروكتس_كور_ترانسلات_كونفيجوراتيون": "aws_solutions_constructs.core.TranslateConfiguration",
    "اوس_سولوتيونس_كونستروكتس_كور_تيكستراكت_بروبس": "aws_solutions_constructs.core.TextractProps",
    "اوس_سولوتيونس_كونستروكتس_كور_تيكستراكت_بوكيت_ديتيلس": "aws_solutions_constructs.core.TextractBucketDetails",
    "اوس_سولوتيونس_كونستروكتس_كور_تيكستراكت_سنس_بروبس": "aws_solutions_constructs.core.TextractSnsProps",
    "اوس_سولوتيونس_كونستروكتس_كور_تيكستراكت_كونفيجوراتيون": "aws_solutions_constructs.core.TextractConfiguration",
    "اوس_سولوتيونس_كونستروكتس_كور_جلوبال_ريست_ابي_ريسبونس": "aws_solutions_constructs.core.GlobalRestApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_جلوبال_لامبدا_ريست_ابي_ريسبونس": "aws_solutions_constructs.core.GlobalLambdaRestApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_جلوي_بروبس": "aws_solutions_constructs.core.GlueProps",
    "اوس_سولوتيونس_كونستروكتس_كور_حالة_ماتشين_بروبس": "aws_solutions_constructs.core.StateMachineProps",
    "اوس_سولوتيونس_كونستروكتس_كور_ديبلوي_جلوي_جوب_ريسبونس": "aws_solutions_constructs.core.DeployGlueJobResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_ديبلوي_ساجيماكير_يندبوينت_ريسبونس": "aws_solutions_constructs.core.DeploySagemakerEndpointResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_دينامو_DB_بروبس": "aws_solutions_constructs.core.DynamoDBProps",
    "اوس_سولوتيونس_كونستروكتس_كور_ريجيونال_ريست_ابي_ريسبونس": "aws_solutions_constructs.core.RegionalRestApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_ريجيونال_لامبدا_ريست_ابي_ريسبونس": "aws_solutions_constructs.core.RegionalLambdaRestApiResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_ساجيماكير_بروبس": "aws_solutions_constructs.core.SagemakerProps",
    "اوس_سولوتيونس_كونستروكتس_كور_سقس_بروبس": "aws_solutions_constructs.core.SqsProps",
    "اوس_سولوتيونس_كونستروكتس_كور_سنس_بروبس": "aws_solutions_constructs.core.SnsProps",
    "اوس_سولوتيونس_كونستروكتس_كور_سيرفيك_يندبوينت_أنواع": "aws_solutions_constructs.core.ServiceEndpointTypes",
    "اوس_سولوتيونس_كونستروكتس_كور_سيكريتس_ماناجير_بروبس": "aws_solutions_constructs.core.SecretsManagerProps",
    "اوس_سولوتيونس_كونستروكتس_كور_سيكوريتي_جمّع_رول_ديفينيتيون": "aws_solutions_constructs.core.SecurityGroupRuleDefinition",
    "اوس_سولوتيونس_كونستروكتس_كور_سينك_بيانات_ستور_بروبس": "aws_solutions_constructs.core.SinkDataStoreProps",
    "اوس_سولوتيونس_كونستروكتس_كور_سينك_ستور_نوع": "aws_solutions_constructs.core.SinkStoreType",
    "اوس_سولوتيونس_كونستروكتس_كور_فبك_بروبس_ضبط": "aws_solutions_constructs.core.VpcPropsSet",
    "اوس_سولوتيونس_كونستروكتس_كور_كفن_ناج_سوبريس_رول": "aws_solutions_constructs.core.CfnNagSuppressRule",
    "اوس_سولوتيونس_كونستروكتس_كور_كلاود_فرونت_بروبس": "aws_solutions_constructs.core.CloudFrontProps",
    "اوس_سولوتيونس_كونستروكتس_كور_كلاود_فرونت_ديستريبوتيون_فور_ابي_جاتيوي_ريسبونس": "aws_solutions_constructs.core.CloudFrontDistributionForApiGatewayResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_كلاودفرونت_S_3_بروبس": "aws_solutions_constructs.core.CloudfrontS3Props",
    "اوس_سولوتيونس_كونستروكتس_كور_كوجنيتو_خيارات": "aws_solutions_constructs.core.CognitoOptions",
    "اوس_سولوتيونس_كونستروكتس_كور_كومبريهيند_اناليسيس_نوع": "aws_solutions_constructs.core.ComprehendAnalysisType",
    "اوس_سولوتيونس_كونستروكتس_كور_كومبريهيند_بروبس": "aws_solutions_constructs.core.ComprehendProps",
    "اوس_سولوتيونس_كونستروكتس_كور_كومبريهيند_سيليكتيون": "aws_solutions_constructs.core.ComprehendSelection",
    "اوس_سولوتيونس_كونستروكتس_كور_كومبريهيند_كونفيجوراتيون": "aws_solutions_constructs.core.ComprehendConfiguration",
    "اوس_سولوتيونس_كونستروكتس_كور_كومبريهيند_وس_كاس": "aws_solutions_constructs.core.ComprehendUseCase",
    "اوس_سولوتيونس_كونستروكتس_كور_كونستروكتس_فيتور_أعلام_ريبورت": "aws_solutions_constructs.core.ConstructsFeatureFlagsReport",
    "اوس_سولوتيونس_كونستروكتس_كور_كونستروكتس_فيتور_أعلام_ريبورت_ينسور": "aws_solutions_constructs.core.ConstructsFeatureFlagsReport.ensure",
    "اوس_سولوتيونس_كونستروكتس_كور_كينيسيس_تدفق_بروبس": "aws_solutions_constructs.core.KinesisStreamProps",
    "اوس_سولوتيونس_كونستروكتس_كور_لامبدا_بروبس": "aws_solutions_constructs.core.LambdaProps",
    "اوس_سولوتيونس_كونستروكتس_كور_مابينج_ريسبونس": "aws_solutions_constructs.core.MappingResponse",
    "اوس_سولوتيونس_كونستروكتس_كور_واف_ويب_اكل_بروبس": "aws_solutions_constructs.core.WafWebAclProps",
    "اوس_سولوتيونس_كونستروكتس_كور_وبتين_الب_بروبس": "aws_solutions_constructs.core.ObtainAlbProps",
    "اوس_سولوتيونس_كونستروكتس_كور_وبتين_ميمكاتشيد_كلوستير_بروبس": "aws_solutions_constructs.core.ObtainMemcachedClusterProps",
    "اوس_سولوتيونس_كونستروكتس_كور_يفينت_بريدج_بروبس": "aws_solutions_constructs.core.EventBridgeProps",
    "اوس_سولوتيونس_كونستروكتس_كور_يفينت_ساورك_بروبس": "aws_solutions_constructs.core.EventSourceProps",
    "اوس_سولوتيونس_كونستروكتس_كور_ينفيرونمينت_فاريابل_ديفينيتيون": "aws_solutions_constructs.core.EnvironmentVariableDefinition",
}

AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_CONSTS = {
}

IMPORT_MODULES = ['aws_solutions_constructs', 'aws_solutions_constructs.aws_fargate_stepfunctions', 'aws_solutions_constructs.core']
IMPORT_CHECK = r"(?<![\w.])(?:aws_solutions_constructs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_HELP = [
    "# aws_solutions_constructs_aws_fargate_stepfunctions - مكتبة aws_solutions_constructs للغة APL",
]

_AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_solutions_constructs_aws_fargate_stepfunctions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_CONSTS:
        return AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_CONSTS[word]
    if word in AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_FUNCS:
        return AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_SOLUTIONS_CONSTRUCTS_AWS_FARGATE_STEPFUNCTIONS_TOKEN.sub(_aws_solutions_constructs_aws_fargate_stepfunctions_replace, text)
