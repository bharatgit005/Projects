import logging

logging.basicConfig(

    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("math_engine")


def add(a, b):
    #Input validation for a and b
    if not isinstance(a, (int, float)):
        logger.error(f"invalid type for a {type(a)} ")
        raise TypeError("first argument must be number")
    

    if not isinstance(b, (int, float)):
        logger.error(f"invalid type for a {type(b)} ")
        raise TypeError("first argument must be number")

    logger.info(f"adding {a} and {b}")
    return a + b

def sub(a, b):
    #Input validation for a and b
    if not isinstance(a, (int, float)):
        logger.error(f"invalid type for a {type(a)} ")
        raise TypeError("first argument must be number")
    

    if not isinstance(b, (int, float)):
        logger.error(f"invalid type for a {type(b)} ")
        raise TypeError("first argument must be number")

    logger.info(f"subtracting {a} and {b} ")
    return a - b

def multiply(a, b):
    #Input validation for a and b
    if not isinstance(a, (int, float)):
        logger.error(f"invalid type for a {type(a)} ")
        raise TypeError("first argument must be number")
    

    if not isinstance(b, (int, float)):
        logger.error(f"invalid type for a {type(b)} ")
        raise TypeError("first argument must be number")


    logger.info(f"multiplicating {a} and {b}")
    return a * b

def divide(a, b):
    if not isinstance(a, (int, float)):
        logger.error(f"invalid type for a {type(a)} ")
        raise TypeError("first argument must be number")
    

    if not isinstance(b, (int, float)):
        logger.error(f"invalid type for a {type(b)} ")
        raise TypeError("first argument must be number")

    logger.info(f"dividing {a} by {b}")

    if(b==0):
        logger.error("Division by zero attempted")
        raise ZeroDivisionError("cannot divide by zero")
    
    return a / b