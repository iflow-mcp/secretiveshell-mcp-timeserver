import sys
import os

# 添加src到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from mcp_timeserver.server import main
import asyncio

if __name__ == "__main__":
    asyncio.run(main())