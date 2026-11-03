from tools.base_tool import BaseTool, AddTool, SubtractTool,  MultiplyTool, DivideTool, PowerTool
from core.models import AgentRecord
from logging import getLogger
import time

logger = getLogger(__name__)


class SimpleAgent:
    def __init__(self, tools):
        self.tools = {tool.name: tool for tool in tools}
        self.last_execution_time: float | None = None
        self.history = []

    def get_tool_descriptions(self, action=None):
        if action is not None:
            tool = self.tools.get(action)

            if tool is None:
                return "No description available."

            return tool.description

        result = "Available tools and their descriptions:\n"

        for tool in self.tools.values():
            result += f"- {tool.name}: {tool.description}\n"

        return result

    def run(self, action: str, a: float, b: float) -> float:
        if action not in self.tools:
            raise ValueError(
                f"Invalid action: {action}."
                f"Available actions: {list(self.tools.keys())}")

        tool = self.tools[action]
        start_time = time.perf_counter()
        try:
            result = tool.execute(a, b)
        finally:
            execution_time = time.perf_counter() - start_time
            self.last_execution_time = execution_time
            logger.info("Tool '%s' executed successfully in %.6f seconds",
                        action, execution_time)
        record = AgentRecord(
            action=action,
            a=a,
            b=b,
            result=result)

        self.history.append(record)
        return result
