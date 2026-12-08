"""مولّد تلقائياً — مكتبة azure_postgresql_auth لـ APL.

مكتبة azure_postgresql_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure_postgresql_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_POSTGRESQL_AUTH_FUNCS = {
    "ازور_بوستجريسقل_اوث_بسيكوبج_2_ينترا_كونيكتيون_ينترا_كونيكتيون": "azure_postgresql_auth.psycopg2.entra_connection.EntraConnection",
    "ازور_بوستجريسقل_اوث_بسيكوبج_3_اسينك_ينترا_كونيكتيون_اسينك_ينترا_كونيكتيون": "azure_postgresql_auth.psycopg3.async_entra_connection.AsyncEntraConnection",
    "ازور_بوستجريسقل_اوث_بسيكوبج_3_اسينك_ينترا_كونيكتيون_اسينك_ينترا_كونيكتيون_كونيكت": "azure_postgresql_auth.psycopg3.async_entra_connection.AsyncEntraConnection.connect",
    "ازور_بوستجريسقل_اوث_بسيكوبج_3_ينترا_كونيكتيون_ينترا_كونيكتيون": "azure_postgresql_auth.psycopg3.entra_connection.EntraConnection",
    "ازور_بوستجريسقل_اوث_بسيكوبج_3_ينترا_كونيكتيون_ينترا_كونيكتيون_كونيكت": "azure_postgresql_auth.psycopg3.entra_connection.EntraConnection.connect",
    "ازور_بوستجريسقل_اوث_سقلالتشيمي_اسينك_ينترا_كونيكتيون_ينابل_ينترا_اوثينتيكاتيون_اسينك": "azure_postgresql_auth.sqlalchemy.async_entra_connection.enable_entra_authentication_async",
    "ازور_بوستجريسقل_اوث_سقلالتشيمي_اسينكبج_إنشاء_اسينكبج_ينجين": "azure_postgresql_auth.sqlalchemy.asyncpg.create_asyncpg_engine",
    "ازور_بوستجريسقل_اوث_سقلالتشيمي_ينترا_كونيكتيون_ينابل_ينترا_اوثينتيكاتيون": "azure_postgresql_auth.sqlalchemy.entra_connection.enable_entra_authentication",
    "ازور_بوستجريسقل_اوث_كور_بارس_برينسيبال_اسم": "azure_postgresql_auth.core.parse_principal_name",
    "ازور_بوستجريسقل_اوث_كور_جلب_ينترا_توكين": "azure_postgresql_auth.core.get_entra_token",
    "ازور_بوستجريسقل_اوث_كور_جلب_ينترا_توكين_اسينك": "azure_postgresql_auth.core.get_entra_token_async",
    "ازور_بوستجريسقل_اوث_كور_جلب_ينترا_كونينفو": "azure_postgresql_auth.core.get_entra_conninfo",
    "ازور_بوستجريسقل_اوث_كور_جلب_ينترا_كونينفو_اسينك": "azure_postgresql_auth.core.get_entra_conninfo_async",
    "ازور_بوستجريسقل_اوث_كور_ديكود_جوت": "azure_postgresql_auth.core.decode_jwt",
    "ازور_بوستجريسقل_اوث_يرورس_ازور_بج_ينترا_خطأ": "azure_postgresql_auth.errors.AzurePgEntraError",
    "ازور_بوستجريسقل_اوث_يرورس_توكين_ديكود_خطأ": "azure_postgresql_auth.errors.TokenDecodeError",
    "ازور_بوستجريسقل_اوث_يرورس_سكوب_بيرميسيون_خطأ": "azure_postgresql_auth.errors.ScopePermissionError",
    "ازور_بوستجريسقل_اوث_يرورس_كريدينتيال_قيمة_خطأ": "azure_postgresql_auth.errors.CredentialValueError",
    "ازور_بوستجريسقل_اوث_يرورس_وسيرنام_يكستراكتيون_خطأ": "azure_postgresql_auth.errors.UsernameExtractionError",
    "ازور_بوستجريسقل_اوث_يرورس_ينترا_كونيكتيون_قيمة_خطأ": "azure_postgresql_auth.errors.EntraConnectionValueError",
}

AZURE_POSTGRESQL_AUTH_CONSTS = {
    "ازور_بوستجريسقل_اوث_فيرسيون": "azure_postgresql_auth.VERSION",
    "ازور_بوستجريسقل_اوث_كور_AZURE_DB_FOR_بوستجريس_SCOPE": "azure_postgresql_auth.core.AZURE_DB_FOR_POSTGRES_SCOPE",
    "ازور_بوستجريسقل_اوث_كور_AZURE_ماناجيمينت_SCOPE": "azure_postgresql_auth.core.AZURE_MANAGEMENT_SCOPE",
}

IMPORT_MODULES = ['azure_postgresql_auth', 'azure_postgresql_auth.core', 'azure_postgresql_auth.errors', 'azure_postgresql_auth.psycopg2.entra_connection', 'azure_postgresql_auth.psycopg3.async_entra_connection', 'azure_postgresql_auth.psycopg3.entra_connection', 'azure_postgresql_auth.sqlalchemy.async_entra_connection', 'azure_postgresql_auth.sqlalchemy.asyncpg', 'azure_postgresql_auth.sqlalchemy.entra_connection']
IMPORT_CHECK = r"(?<![\w.])(?:azure_postgresql_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_POSTGRESQL_AUTH_HELP = [
    "# azure_postgresql_auth - مكتبة azure_postgresql_auth للغة APL",
]

_AZURE_POSTGRESQL_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_postgresql_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_POSTGRESQL_AUTH_CONSTS:
        return AZURE_POSTGRESQL_AUTH_CONSTS[word]
    if word in AZURE_POSTGRESQL_AUTH_FUNCS:
        return AZURE_POSTGRESQL_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_POSTGRESQL_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_POSTGRESQL_AUTH_TOKEN.sub(_azure_postgresql_auth_replace, text)
