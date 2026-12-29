Last updated: 2026-12-08

# مكتبة azure_postgresql_auth للغة APL

مكتبة azure_postgresql_auth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `azure_postgresql_auth`.

## التثبيت

```
عمار مكتبة تحميل azure_postgresql_auth
```

أو من داخل مشروعك:

```apl
استورد azure_postgresql_auth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `azure_postgresql_auth`، فلازم تكون متسطبة:

```
pip install azure-postgresql-auth
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 20، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ازور_بوستجريسقل_اوث_بسيكوبج_2_ينترا_كونيكتيون_ينترا_كونيكتيون` | `azure_postgresql_auth.psycopg2.entra_connection.EntraConnection` | دالة |
| `ازور_بوستجريسقل_اوث_بسيكوبج_3_اسينك_ينترا_كونيكتيون_اسينك_ينترا_كونيكتيون` | `azure_postgresql_auth.psycopg3.async_entra_connection.AsyncEntraConnection` | دالة |
| `ازور_بوستجريسقل_اوث_بسيكوبج_3_اسينك_ينترا_كونيكتيون_اسينك_ينترا_كونيكتيون_كونيكت` | `azure_postgresql_auth.psycopg3.async_entra_connection.AsyncEntraConnection.connect` | دالة |
| `ازور_بوستجريسقل_اوث_بسيكوبج_3_ينترا_كونيكتيون_ينترا_كونيكتيون` | `azure_postgresql_auth.psycopg3.entra_connection.EntraConnection` | دالة |
| `ازور_بوستجريسقل_اوث_بسيكوبج_3_ينترا_كونيكتيون_ينترا_كونيكتيون_كونيكت` | `azure_postgresql_auth.psycopg3.entra_connection.EntraConnection.connect` | دالة |
| `ازور_بوستجريسقل_اوث_سقلالتشيمي_اسينك_ينترا_كونيكتيون_ينابل_ينترا_اوثينتيكاتيون_اسينك` | `azure_postgresql_auth.sqlalchemy.async_entra_connection.enable_entra_authentication_async` | دالة |
| `ازور_بوستجريسقل_اوث_سقلالتشيمي_اسينكبج_إنشاء_اسينكبج_ينجين` | `azure_postgresql_auth.sqlalchemy.asyncpg.create_asyncpg_engine` | دالة |
| `ازور_بوستجريسقل_اوث_سقلالتشيمي_ينترا_كونيكتيون_ينابل_ينترا_اوثينتيكاتيون` | `azure_postgresql_auth.sqlalchemy.entra_connection.enable_entra_authentication` | دالة |
| `ازور_بوستجريسقل_اوث_كور_بارس_برينسيبال_اسم` | `azure_postgresql_auth.core.parse_principal_name` | دالة |
| `ازور_بوستجريسقل_اوث_كور_جلب_ينترا_توكين` | `azure_postgresql_auth.core.get_entra_token` | دالة |
| `ازور_بوستجريسقل_اوث_كور_جلب_ينترا_توكين_اسينك` | `azure_postgresql_auth.core.get_entra_token_async` | دالة |
| `ازور_بوستجريسقل_اوث_كور_جلب_ينترا_كونينفو` | `azure_postgresql_auth.core.get_entra_conninfo` | دالة |
| `ازور_بوستجريسقل_اوث_كور_جلب_ينترا_كونينفو_اسينك` | `azure_postgresql_auth.core.get_entra_conninfo_async` | دالة |
| `ازور_بوستجريسقل_اوث_كور_ديكود_جوت` | `azure_postgresql_auth.core.decode_jwt` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_ازور_بج_ينترا_خطأ` | `azure_postgresql_auth.errors.AzurePgEntraError` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_توكين_ديكود_خطأ` | `azure_postgresql_auth.errors.TokenDecodeError` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_سكوب_بيرميسيون_خطأ` | `azure_postgresql_auth.errors.ScopePermissionError` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_كريدينتيال_قيمة_خطأ` | `azure_postgresql_auth.errors.CredentialValueError` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_وسيرنام_يكستراكتيون_خطأ` | `azure_postgresql_auth.errors.UsernameExtractionError` | دالة |
| `ازور_بوستجريسقل_اوث_يرورس_ينترا_كونيكتيون_قيمة_خطأ` | `azure_postgresql_auth.errors.EntraConnectionValueError` | دالة |
| `ازور_بوستجريسقل_اوث_فيرسيون` | `azure_postgresql_auth.VERSION` | ثابت |
| `ازور_بوستجريسقل_اوث_كور_AZURE_DB_FOR_بوستجريس_SCOPE` | `azure_postgresql_auth.core.AZURE_DB_FOR_POSTGRES_SCOPE` | ثابت |
| `ازور_بوستجريسقل_اوث_كور_AZURE_ماناجيمينت_SCOPE` | `azure_postgresql_auth.core.AZURE_MANAGEMENT_SCOPE` | ثابت |
