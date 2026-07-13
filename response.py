from fastapi import FastAPI, HTTPException, status

def Response(status_code, error, message, data):
    "statusCode"= status_code,
    "error"= error,
    "message"=message,
    "data"=data