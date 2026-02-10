# app/routes/sql_routes.py

from fastapi import APIRouter
from app.utils.logger import get_logger
from app.services.llm import get_llm, write_sql_query, answer_user_query
from app.db.db_func import get_schema, run_query
from mysql.connector import Error
from app.model.model import QueryRequest, TextRequest

logger = get_logger("text_to_sql")

router = APIRouter(prefix="/sql", tags=["Text to SQL"])

@router.get("/")
def root():
    logger.info("✅ Root endpoint accessed: Text to SQL API is running")
    return {"message": "Text to SQL API is running"}


@router.post("/convertQuestionToText")
def convert_text_to_sql(request: TextRequest):
    question = request.question
    logger.info(f"📥 Received user question: {question}")

    try:
        # Step 1: Fetch schema
        logger.info("🔍 Fetching database schema...")
        schema = get_schema()
        if not schema:
            logger.warning("⚠️ Schema is empty or could not be fetched.")
        else:
            logger.info(f"✅ Database schema fetched successfully. Total columns: {len(schema)}")

        # Step 2: Generate SQL query using LLM
        logger.info("🤖 Generating SQL query using LLM...")
        llm = get_llm()
        sql_query = write_sql_query(llm, lambda: schema, question)
        logger.info(f"✅ SQL query generated:\n{sql_query}")

        # Step 3: Execute SQL query
        logger.info("💾 Executing SQL query on the database...")
        sql_result = run_query(sql_query)
        logger.info(f"✅ SQL query executed successfully. Rows returned: {len(sql_result)}")

        # Step 4: Generate natural language answer
        logger.info("✍️ Generating natural language answer from SQL result...")
        answer = answer_user_query(
            llm,
            lambda: schema,  # <--- MUST be lambda: schema
            question,
            sql_query,
            str(sql_result)
        )
        logger.info("✅ Answer generated successfully")

        return {
            "question": question,
            "sql_query": sql_query,
            "sql_result": sql_result,
            "answer": answer
        }

    except Error as e:
        logger.error(f"❌ Database error: {e}")
        return {"error": "Database error occurred", "details": str(e)}
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
        return {"error": "Unexpected error occurred", "details": str(e)}


@router.post("/getqueryresult")
def get_query_result(request: QueryRequest):
    query = request.query
    logger.info(f"📥 Received SQL query for execution: {query}")

    try:
        logger.info("💾 Executing SQL query on the database...")
        sql_result = run_query(query)
        logger.info(f"✅ SQL query executed successfully. Rows returned: {len(sql_result)}")

        return {
            "sql_query": query,
            "sql_result": sql_result
        }

    except Error as e:
        logger.error(f"❌ Database error: {e}")
        return {"error": "Database error occurred", "details": str(e)}
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
        return {"error": "Unexpected error occurred", "details": str(e)}
