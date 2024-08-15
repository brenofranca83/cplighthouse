from dataclasses import dataclass
from enum import Enum, IntEnum, unique
from pathlib import Path


@dataclass(frozen=True)
class Location:
    path: Path
    line: int = 0
    column: int = 0


@unique
class ChallengeType(Enum):
    TECHNICAL = (1, "Technical Challenge", "TC")
    NON_TECHNICAL = (2, "Non-technical Challenge", "NTC")

    def __new__(cls, type_id: int, title: str, acronym: str):
        obj = object.__new__(cls)
        obj._value_ = type_id
        obj.title = title
        obj.acronym = acronym
        return obj

    def to_dict(self):
        return {"id": self.value, "title": self.title, "acronym": self.acronym}


@unique
class ChallengeCategory(Enum):
    ARCHITECTURE = (1, "Architecture", ChallengeType.TECHNICAL)
    BUILDING = (2, "Building", ChallengeType.TECHNICAL)
    CODE = (3, "Code", ChallengeType.TECHNICAL)
    CULTURE = (4, "Culture", ChallengeType.NON_TECHNICAL)
    DEPLOYMENT = (5, "Deployment", ChallengeType.TECHNICAL)
    DEVELOPMENT = (6, "Development Practices", ChallengeType.TECHNICAL)
    INFRASTRUCTURE = (7, "Infrastructure", ChallengeType.TECHNICAL)
    OPERATIONS = (8, "Operations", ChallengeType.TECHNICAL)
    ORGANIZATION = (9, "Organization", ChallengeType.NON_TECHNICAL)
    PIPELINE = (10, "Pipeline", ChallengeType.TECHNICAL)
    SECURITY = (11, "Security", ChallengeType.TECHNICAL)
    TECHNOLOGY = (12, "Technology", ChallengeType.TECHNICAL)
    TESTING = (13, "Testing", ChallengeType.TECHNICAL)

    def __new__(cls, category_id: int, title: str, category_type: ChallengeType):
        obj = object.__new__(cls)
        obj._value_ = category_id
        obj.title = title
        obj.type = category_type
        return obj

    def to_dict(self):
        return {"id": self.value, "title": self.title, "type": self.type.to_dict()}


@unique
class Challenge(Enum):
    FAKE_SUCCESS = (ChallengeCategory.PIPELINE, 1, "Fake success")
    RETRY_FAILURE = (ChallengeCategory.PIPELINE, 2, "Retry failure")
    MANUAL_JOBS = (ChallengeCategory.PIPELINE, 3, "Manual jobs")
    DEPENDENCY_FUZZY_VERSION = (
        ChallengeCategory.BUILDING,
        4,
        "Dependency fuzzy version",
    )
    LATE_MERGING = (ChallengeCategory.DEVELOPMENT, 5, "Late merging")
    BROKEN_RELEASE_BRANCH = (ChallengeCategory.DEVELOPMENT, 6, "Broken release branch")
    SKIP_FAILED_TESTS = (ChallengeCategory.TESTING, 7, "Skip failed tests")
    SLOW_BUILD = (ChallengeCategory.BUILDING, 8, "Slow build")
    MISALIGNED_LOCAL_AND_REMOTE = (
        ChallengeCategory.DEVELOPMENT,
        9,  # deduplicated with 137, INFREQUENT_REPOSITORY_COMMITS
        "Misaligned local and remote",
    )
    MISSING_STABLE_RELEASE_BRANCH = (
        ChallengeCategory.DEVELOPMENT,
        10,
        "Missing stable release branch",
    )
    PIPELINE_DEPENDENCY_FUZZY_VERSION = (
        ChallengeCategory.PIPELINE,
        11,
        "Pipeline dependency fuzzy version",
    )
    MISSING_PACKAGE_MANAGEMENT = (
        ChallengeCategory.PIPELINE,
        12,
        "Missing package management",
    )
    MONOLITHIC_BUILDS = (ChallengeCategory.PIPELINE, 13, "Monolithic builds")
    BUILDS_STEPS_OUT_OF_ORDER = (
        ChallengeCategory.PIPELINE,
        14,
        "Build steps out of order",
    )
    TASKS_NOT_REPORTED = (
        ChallengeCategory.PIPELINE,
        15,
        "Tasks not reported in build output",
    )
    MISSING_BUILD_NOTIFICATION = (
        ChallengeCategory.PIPELINE,
        16,
        "Missing build notification",
    )
    IRRELEVANT_INFORMATION = (
        ChallengeCategory.PIPELINE,
        17,
        "Irrelevant information on build reports",
    )
    TIMEOUT_NOT_PROPERLY_CONFIGURED = (
        ChallengeCategory.PIPELINE,
        18,
        "Time-out not properly configured",
    )
    HARDCODED_AUTHENTICATION_DATA = (
        ChallengeCategory.SECURITY,
        19,
        "Hardcoded authentication data",
    )
    ABSOLUTE_PATHS = (
        ChallengeCategory.BUILDING,
        20,
        "Absolute/Machine-dependent paths",
    )
    BUILDING_COUPLED_TO_IDE = (
        ChallengeCategory.BUILDING,
        21,
        "Building coupled to IDE",
    )
    LACK_OF_PRODUCTION_LIKE_TESTING = (
        ChallengeCategory.TESTING,
        22,
        "Lack of production-like testing",
    )
    PRODUCTION_RESOURCES_USED_IN_TESTING = (
        ChallengeCategory.TESTING,
        23,
        "Production resources used in testing",
    )
    NON_REPRODUCIBLE_BUILD = (
        ChallengeCategory.TESTING,
        24,
        "Non-reproducible build due to the lack of automated tests",
    )
    FLAKY_TESTS = (ChallengeCategory.TESTING, 25, "Flaky tests")
    DEPLOYMENT_OF_LOCALLY_GENERATED_ARTIFACTS = (
        ChallengeCategory.DEPLOYMENT,
        26,  # deduplicated with 135, MANUAL_DEPLOYMENT
        "Deployment of locally generated artifacts",
    )
    MISSING_ROLLBACK_STRATEGY = (
        ChallengeCategory.DEPLOYMENT,
        27,
        "Missing rollback strategy",
    )
    REDIRECTING_SCRIPTS_INTO_INTERPRETERS = (
        ChallengeCategory.PIPELINE,
        28,
        "Redirecting scripts into interpreters",
    )
    BYPASSING_SECURITY_CHECKS = (
        ChallengeCategory.SECURITY,
        29,
        "Bypassing security checks",
    )
    USING_IRRELEVANT_PROPERTIES = (
        ChallengeCategory.PIPELINE,
        30,
        "Using irrelevant properties",
    )
    COMMANDS_UNRELATED_TO_PHASE = (
        ChallengeCategory.PIPELINE,
        31,
        "Commands unrelated to the phase",
    )
    ADMIN_BY_DEFAULT = (ChallengeCategory.SECURITY, 32, "Admin by default")
    EMPTY_PASSWORD = (ChallengeCategory.SECURITY, 33, "Empty password")
    HARD_CODED_SECRET = (
        ChallengeCategory.SECURITY,
        34,  # deduplicated with 130, SENSITIVE_INFORMATION_LEAK
        "Hard-coded secret",
    )
    INVALID_IP_ADDRESS_BINDING = (
        ChallengeCategory.SECURITY,
        35,
        "Invalid IP address binding",
    )
    SUSPICIOUS_COMMENT = (
        ChallengeCategory.SECURITY,
        36,
        "Suspicious comment",
    )
    HTTP_WITHOUT_TLS = (ChallengeCategory.SECURITY, 37, "Use of HTTP without TLS")
    WEAK_CRYPTO_ALGORITHMS = (
        ChallengeCategory.SECURITY,
        38,
        "Use of weak cryptographic algorithms",
    )
    MICROSERVICE_COMMUNICATION_TIME_COSTS = (
        ChallengeCategory.ARCHITECTURE,
        39,
        "Time costs by communication between microservices",
    )
    MICROSERVICE_INTERACTION_FREQUENCY = (
        ChallengeCategory.ARCHITECTURE,
        40,
        "Interaction frequency of microservices",
    )
    MICROSERVICE_COMMUNICATION_OVERHEAD = (
        ChallengeCategory.ARCHITECTURE,
        41,
        "Message communication overhead between microservices",
    )
    MICROSERVICE_CHOREOGRAPHY = (
        ChallengeCategory.ARCHITECTURE,
        42,
        "Deployment and choreography of microservices",
    )
    EXTERNAL_API_DECISION = (
        ChallengeCategory.ARCHITECTURE,
        43,
        "External API decision",
    )
    INTERSERVICE_MESSAGE_PERSISTENCE = (
        ChallengeCategory.ARCHITECTURE,
        44,
        "Inter-service message persistence decision",
    )
    E2E_TRACING = (ChallengeCategory.ARCHITECTURE, 45, "End-to-end tracing decision")
    ANTI_SINGLETON = (ChallengeCategory.CODE, 46, "Anti-singleton")
    LARGE_CLASS = (ChallengeCategory.CODE, 47, "Large class")
    LONG_PARAMETER_LIST = (ChallengeCategory.CODE, 48, "Long parameter list")
    MANY_FIELDS_NOT_COMPLEX = (
        ChallengeCategory.CODE,
        49,
        "Many field attributes but not complex",
    )
    SPECULATIVE_GENERALITY = (
        ChallengeCategory.CODE,
        50,
        "Speculative generality",
    )
    SENSITIVE_EQUALITY = (ChallengeCategory.TESTING, 51, "Sensitive equality")
    GOD_CLASS = (ChallengeCategory.CODE, 52, "God class")
    NPATH_COMPLEXITY = (ChallengeCategory.CODE, 53, "NPath complexity")
    HIGH_CYCLOMATIC_COMPLEXITY = (
        ChallengeCategory.CODE,
        148,  # deduplicated with 54, cyclomatic complexity
        "High cyclomatic complexity",
    )
    LOOSE_COUPLING = (ChallengeCategory.CODE, 55, "Loose coupling")
    TOO_MANY_METHODS = (ChallengeCategory.CODE, 57, "Too many methods")
    TOO_MANY_FIELDS = (ChallengeCategory.CODE, 58, "Too many fields")
    DUPLICATED_CODE = (ChallengeCategory.CODE, 59, "Duplicated code")
    DEAD_CODE = (ChallengeCategory.CODE, 61, "Dead code")
    ASSERTION_ROULETTE = (ChallengeCategory.TESTING, 62, "Assertion roulette")
    CONDITIONAL_TEST_LOGIC = (ChallengeCategory.TESTING, 63, "Conditional test logic")
    CONSTRUCTOR_INITIALIZATION = (
        ChallengeCategory.TESTING,
        64,
        "Constructor initialization",
    )
    DUPLICATE_ASSERTION = (ChallengeCategory.TESTING, 65, "Duplicate assert")
    EMPTY_TEST = (ChallengeCategory.TESTING, 66, "Empty test")
    EXCEPTION_CATCHING_THROWING = (
        ChallengeCategory.TESTING,
        67,
        "Exception catching throwing",
    )
    GENERAL_FIXTURE = (ChallengeCategory.TESTING, 68, "General fixture")
    IGNORED_TEST = (ChallengeCategory.TESTING, 69, "Ignored test")
    MYSTERY_GUEST = (ChallengeCategory.TESTING, 70, "Mystery guest")
    PRINT_STATEMENT = (ChallengeCategory.TESTING, 71, "Print statement")
    REDUNDANT_ASSERTION = (ChallengeCategory.TESTING, 72, "Redundant assertion")
    RESOURCE_OPTIMISM = (ChallengeCategory.TESTING, 73, "Resource optimism")
    SLEEPY_TEST = (ChallengeCategory.TESTING, 75, "Sleepy test")
    UNKNOWN_TEST = (ChallengeCategory.TESTING, 76, "Unknown test")
    MAGIC_NUMBER_TEST = (ChallengeCategory.TESTING, 77, "Magic number test")
    EAGER_TEST = (ChallengeCategory.TESTING, 78, "Eager test")
    LAZY_TEST = (ChallengeCategory.TESTING, 79, "Lazy test")
    NOTIFICATION_TARGET = (ChallengeCategory.OPERATIONS, 80, "Notification target")
    NOTIFICATION_SNR = (
        ChallengeCategory.OPERATIONS,
        81,
        "Notification signal to noise ratio",
    )
    INTEROPERABILITY_BETWEEN_SYSTEMS = (
        ChallengeCategory.OPERATIONS,
        82,
        "Interoperability between developed and external systems",
    )
    MISSING_CASE_DEFAULT = (
        ChallengeCategory.SECURITY,
        83,
        "Missing default in case statement",
    )
    NO_INTEGRITY_CHECK = (
        ChallengeCategory.SECURITY,
        84,
        "No integrity check",
    )
    MANY_COOKS_SPOIL = (
        ChallengeCategory.DEVELOPMENT,
        85,
        "Many cooks spoil (Developer count)",
    )
    SILOS = (
        ChallengeCategory.DEVELOPMENT,
        86,
        "Silos (disjointness in developer groups)",
    )
    BOSS_NOT_AROUND = (
        ChallengeCategory.DEVELOPMENT,
        87,
        "Boss is not around (highest contributor’s code)",
    )
    MINORS_ARE_SPOILERS = (
        ChallengeCategory.DEVELOPMENT,
        88,
        "Minors are spoilers (minor contributors)",
    )
    UNFOCUSED_CONTRIBUTION = (
        ChallengeCategory.DEVELOPMENT,
        89,
        "Unfocused contribution",
    )
    RECURSIVE_RM_AFTER_MKTEMP = (
        ChallengeCategory.SECURITY,
        90,
        "rmRecursiveAfterMktempD",
    )
    CURL_USE_FLAG_F = (ChallengeCategory.CODE, 91, "curlUseFlagF")
    TAR_RM_SOMETHING = (ChallengeCategory.SECURITY, 92, "tarSomethingRmTheSomething")
    APK_NO_CACHE = (ChallengeCategory.SECURITY, 93, "apkAddUseNoCache")
    APT_NO_RECOMMENDS = (ChallengeCategory.SECURITY, 94, "aptGetInstallUseNoRec")
    GPG_BATCH_FLAG = (ChallengeCategory.BUILDING, 96, "gpgUseBatchFlag")
    SHA259_ONE_SPACE = (ChallengeCategory.BUILDING, 97, "sha256sumEchoOneSpace")
    GPG_HA_POOLS = (ChallengeCategory.BUILDING, 98, "gpgUseHaPools")
    CONFIGURE_BUILD_FLAGS = (ChallengeCategory.CODE, 99, "configureUseBuildFlag")
    APT_RM_LISTS = (ChallengeCategory.SECURITY, 101, "aptGetInstallRmAptLists")
    APT_USE_YES = (ChallengeCategory.BUILDING, 102, "aptGetInstallUseY")
    APT_UPDATE_INSTALL = (
        ChallengeCategory.BUILDING,
        103,
        "aptGetUpdatePrecedesInstall",
    )
    GPG_VERIFY_RM = (ChallengeCategory.SECURITY, 104, "gpgVerifyAscRmAsc")
    IMPROPER_ALIGNMENT = (ChallengeCategory.CODE, 105, "Improper alignment")
    LONG_STATEMENT = (ChallengeCategory.CODE, 106, "Long statement")
    UNGUARDED_VARIABLE = (ChallengeCategory.CODE, 107, "Unguarded variable")
    MISPLACE_ATTRIBUTE = (ChallengeCategory.CODE, 108, "Misplace attribute")
    MULTIFACETED_ABSTRACTION = (ChallengeCategory.CODE, 109, "Multifaceted abstraction")
    DUPLICATE_BLOCK = (ChallengeCategory.CODE, 110, "Duplicate block")
    LONG_RESOURCE = (ChallengeCategory.CODE, 111, "Long resource")
    TOO_MANY_ATTRIBUTES = (ChallengeCategory.CODE, 112, "Too many attributes")
    AVOID_COMMENTS = (ChallengeCategory.CODE, 113, "Avoid comments")
    IMPROPER_QUOTE_USAGE = (ChallengeCategory.CODE, 114, "Improper quote usage")
    INSUFFICIENT_MODULARIZATION = (
        ChallengeCategory.CODE,
        115,
        "Insufficient modularization",
    )
    WEAKENED_MODULARITY = (ChallengeCategory.CODE, 116, "Weakened modularity")
    UNSTRUCTURED_MODULE = (ChallengeCategory.CODE, 117, "Unstructured module")
    DEMETER_LAW = (ChallengeCategory.CODE, 118, "Law of demeter")
    INCLUDE_CONSISTENCY = (ChallengeCategory.CODE, 119, "Include consistency")
    HYPHENS = (ChallengeCategory.CODE, 120, "Hyphens")
    EMPTY_DEFAULT = (ChallengeCategory.CODE, 121, "Empty default")
    IDENTIFY_CLOUD_PROVIDER = (
        ChallengeCategory.INFRASTRUCTURE,
        122,
        "Identify the use of a cloud provider vs. on-premises",
    )
    LACK_OF_CODE_REUSE = (
        ChallengeCategory.ARCHITECTURE,
        123,
        "Lack of code reuse techniques",
    )
    LEGACY_DEPENDENCIES = (
        ChallengeCategory.TECHNOLOGY,
        124,
        "Legacy dependencies",
    )
    LACK_OF_PERSISTENT_LOGS = (
        ChallengeCategory.INFRASTRUCTURE,
        125,
        "Lack of persistent logs",
    )
    UNLIMITED_CLOUD_RESOURCES = (
        ChallengeCategory.TECHNOLOGY,
        126,
        "Unlimited use of cloud resources and container clusters",
    )
    PLATFORM_SCALABILITY_ISSUES = (
        ChallengeCategory.TECHNOLOGY,
        127,
        "Platforms with scalability issues",
    )
    SCALABILITY_SINGLE_NODE_RDBMS = (
        ChallengeCategory.ARCHITECTURE,
        128,
        "Scalability of single-node relational databases",
    )
    INADEQUATE_DEPENDENCIES_FOR_DEPLOYMENT = (
        ChallengeCategory.TECHNOLOGY,
        129,
        "Inadequate dependencies for automated deployment",
    )
    EVENTUAL_CONSISTENCY_ARCHITECTURE = (
        ChallengeCategory.ARCHITECTURE,
        131,
        "Eventual consistency based architecture",
    )
    ENGINEERING_EFFORT_JUSTIFICATION = (
        ChallengeCategory.CULTURE,
        132,
        "Hard to justify engineering efforts",
    )
    ARCHITECTURE_DEVIATIONS = (
        ChallengeCategory.ARCHITECTURE,
        133,
        "Architecture deviations",
    )
    POOR_INTEGRATION_BETWEEN_TEAMS = (
        ChallengeCategory.ORGANIZATION,
        134,
        "Poor integration between different teams",
    )
    CHANGE_RESISTANCE = (
        ChallengeCategory.CULTURE,
        136,
        "Change resistance",
    )
    EXTERNAL_INTEGRATIONS_ENVIRONMENTS = (
        ChallengeCategory.INFRASTRUCTURE,
        138,
        "External integrations not available in all environments",
    )
    PIPELINE_QUALITY_CRITERIA = (
        ChallengeCategory.PIPELINE,
        139,
        "Pipelines with diverging quality criteria on different environments",
    )
    PIPELINE_LACK_OF_AUTOMATED_TESTS = (
        ChallengeCategory.TESTING,
        140,
        "Lack of automated tests in the pipeline",
    )
    ASSESSMENT_AFTER_PROJECT_SCOPE = (
        ChallengeCategory.ORGANIZATION,
        141,
        "Technical assessment performed after fixing project scope",
    )
    TIME_PRESSURE = (ChallengeCategory.CULTURE, 142, "Time pressure")
    PIPELINE_LACK_OF_REUSE = (
        ChallengeCategory.PIPELINE,
        143,
        "Lack of reuse techniques in pipelines",
    )
    DIFFICULT_TEST_COVERAGE = (
        ChallengeCategory.TESTING,
        144,
        "Difficulty in maintaining test coverage",
    )
    DATABASE_SHARING = (ChallengeCategory.ARCHITECTURE, 145, "Database sharing")
    DIFFERENT_TEAMS = (
        ChallengeCategory.ORGANIZATION,
        146,
        "Different development and support teams",
    )
    CLOUD_EXPERTISE = (
        ChallengeCategory.TECHNOLOGY,
        149,
        "Assessment of team expertise on efficient use of cloud computing services",
    )
    CANT_USE_TECHNICAL_SOLUTION = (
        ChallengeCategory.TECHNOLOGY,
        150,
        "Not using known technical solutions to comply with the organization's policies",
    )
    UNNECESSARY_OPERATIONS_BETWEEN_SERVICES = (
        ChallengeCategory.ARCHITECTURE,
        151,
        "Unnecessary operations between services",
    )
    DISTRIBUTED_ARCHITECTURE_LACK_OF_COHESION = (
        ChallengeCategory.ARCHITECTURE,
        152,
        "Lack of cohesion in a distributed architecture",
    )

    def __new__(cls, category: ChallengeCategory, tc_id: int, title: str):
        obj = object.__new__(cls)
        obj._value_ = tc_id
        obj.category = category
        obj.title = title
        return obj

    @property
    def type(self):
        return self.category.type

    def to_dict(self):
        return {
            "id": self.value,
            "title": self.title,
            "category": self.category.to_dict(),
        }


@unique
class DeduplicatedChallenges(IntEnum):
    ID_SKIPPED_TESTS = 147
    ID_SENSITIVE_EQUALITY = 74
    ID_CURL_USE_HTTPS_URL = 95
    ID_WGET_USE_HTTPS_URL = 100
    ID_SENSITIVE_INFORMATION_LEAK = 130

    @classmethod
    def is_a(cls, challenge_id) -> bool:
        _id = int(challenge_id)
        return _id in cls.__members__.values()
