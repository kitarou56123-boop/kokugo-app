import asyncio,re,sys,os,json
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
async def main(): pass
