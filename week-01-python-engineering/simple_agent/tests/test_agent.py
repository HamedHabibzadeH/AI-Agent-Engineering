from core.agent import SimpleAgent
from tools.base_tool import AddTool, DivideTool, MultiplyTool
import pytest


@pytest.fixture
def agent():
    return SimpleAgent([AddTool(), MultiplyTool(), DivideTool()])


def test_multiple_operations(agent):
    assert agent.run("add", 2, 3) == 5
    assert agent.run("multiply", 4, 6) == 24
    assert agent.run("divide", 10, 2) == 5

    assert len(agent.history) == 3


def test_execution_time_initialization(agent):
    assert agent.last_execution_time is None

    agent.run("add", 2, 3)

    assert agent.last_execution_time is not None
    assert agent.last_execution_time >= 0


def test_execution_time_on_error(agent):
    with pytest.raises(ZeroDivisionError):
        agent.run("divide", 10, 0)

    assert agent.last_execution_time is not None
    assert agent.last_execution_time >= 0
    assert agent.history == []
