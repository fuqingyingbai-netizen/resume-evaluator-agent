"""
Coze Workflow 工具 - 调用平台上的工作流执行简历评估
"""
import os
import json
import subprocess
from langchain.tools import tool
from coze_coding_utils.log.write_log import request_context
from coze_coding_utils.runtime_ctx.context import new_context

WORKFLOW_ID = "7645209501217521714"

@tool
def resume_evaluation_workflow(file_url: str = "") -> str:
    """
    调用 Coze 平台上的 re_workflow 工作流进行简历评估。
    
    Args:
        file_url: 简历文件的URL地址（支持PDF/Word格式），可选参数。
                 如果为空，则需要用户在后续对话中提供简历文本内容。
    
    Returns:
        工作流执行结果，包含评估报告的JSON格式数据
    """
    ctx = request_context.get() or new_context(method="resume_evaluation_workflow")
    
    try:
        cmd = [
            "python",
            "/skills/public/prod/coze-asset-runner/workflow-runner/scripts/workflow_runner.py",
            "run",
            WORKFLOW_ID,
            "--parameters",
            json.dumps({"file_url": file_url})
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode != 0:
            return f"工作流执行失败: {result.stderr}"
        
        return result.stdout
        
    except subprocess.TimeoutExpired:
        return "工作流执行超时，请稍后重试"
    except Exception as e:
        return f"调用工作流时发生错误: {str(e)}"


@tool
def get_workflow_info() -> str:
    """
    获取 re_workflow 工作流的详细信息，包括输入输出参数说明。
    
    Returns:
        工作流的详细配置信息
    """
    try:
        cmd = [
            "python",
            "/skills/public/prod/coze-asset-runner/workflow-runner/scripts/workflow_runner.py",
            "info",
            WORKFLOW_ID
        ]
        
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode != 0:
            return f"获取工作流信息失败: {result.stderr}"
        
        return result.stdout
        
    except Exception as e:
        return f"获取工作流信息时发生错误: {str(e)}"
