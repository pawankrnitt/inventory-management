import math
from functools import wraps
from http import HTTPStatus
from typing import Callable

from fastapi import HTTPException
from slowapi.errors import RateLimitExceeded

from config.config import AppConfig
from config.log_config import getLogger
from schemas.common import PaginatedResponse
from src.utils import commitDatabaseSessions, rollbackDatabaseSessions

logger = getLogger()

def apiHandler(maxErrorLimit: int = 100):
    def wrapperFunction(controllerFunction: Callable):
        @wraps(controllerFunction)
        async def handlerFunction(*args, **kwargs):
            logger.info(f"Executing {controllerFunction.__name__}")
            try:
                result = await controllerFunction(*args, **kwargs)
                await commitDatabaseSessions(kwargs)
                logger.info(f"Successfully completed {controllerFunction.__name__}")
                return result
            except RateLimitExceeded as err:
                await rollbackDatabaseSessions(kwargs)
                raise HTTPException(
                    status_code=HTTPStatus.TOO_MANY_REQUESTS,
                    detail="You have exceeded the rate limit for this action.",
                )
            except HTTPException as err:
                await rollbackDatabaseSessions(kwargs)
                logger.error(
                    f"HTTPException handled in {controllerFunction.__name__}: {err.status_code} - {err.detail}"
                )
                raise HTTPException(status_code=err.status_code, detail=err.detail)
            except Exception as err:
                await rollbackDatabaseSessions(kwargs)
                if AppConfig.TRY_EXCEPT_DISABLED:
                    raise err
                logger.error(
                    f"Exception handled in {controllerFunction.__name__}: \n {args} \n {kwargs}"
                )
                errorMessage = str(err)
                if len(errorMessage) > maxErrorLimit:
                    errorMessage = f"{errorMessage[:maxErrorLimit]}..."
                raise HTTPException(
                    status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                    detail=f"Exception occured in {controllerFunction.__name__} \n {errorMessage}",
                )

        return handlerFunction

    return wrapperFunction

def paginatedApiHandler():
    def wrapperFunction(controllerFunction: Callable):
        @wraps(controllerFunction)
        async def handlerFunction(*args, **kwargs):
            logger.info(f"Executing {controllerFunction.__name__}")
            result, totalCount = await controllerFunction(*args, **kwargs)

            pageSize = kwargs.get("limit", kwargs.get("pageSize", 100))
            totalPages = (
                1
                if result is None or len(result) == totalCount
                else math.ceil(totalCount / pageSize)
            )
            return PaginatedResponse(items=result, count=totalCount, pages=totalPages)

        return handlerFunction

    return wrapperFunction
