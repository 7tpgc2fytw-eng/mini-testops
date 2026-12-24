# Mini project - Mini TestOps
First software project
## Target
做一个模拟通信设备的自动化测试小平台

## Timeline
Day 1: project setup complete.
Day 2: 
        ## Run
        python3.10 -m venv .venv
        source .venv/bin/activate
        pip install fastapi uvicorn
        uvicorn app.main:app --reload

        Then open http://127.0.0.1:8000/health