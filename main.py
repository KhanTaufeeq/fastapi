from fastapi import FastAPI, HTTPException
from datetime import date
from typing import Annotated
from datetime import datetime
from pydantic import BaseModel, PositiveInt
import psycopg2
import asyncpg
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

