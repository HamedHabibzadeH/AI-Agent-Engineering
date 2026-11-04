from core.agent import SimpleAgent
from tools.base_tool import AddTool, DivideTool, MultiplyTool, SubtractTool, PowerTool
import pytest
from tools.base_tool import BaseTool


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


def test_invalid_action(agent):
    with pytest.raises(ValueError):
        agent.run("unknown_tool", 2, 3)
        assert agent.history == []


@pytest.mark.parametrize(
    "action, a, b, expected",
    [
        ("add", 4, 6, 10),
        ("subtract", 10, 3, 7),
        ("multiply", 4, 5, 20),
        ("divide", 10, 2, 5),
        ("power", 2, 3, 8),
    ]
)
def test_calculator_tools(action, a, b, expected):
    pass


def test_valid_tool_description(agent):
    description = agent.get_tool_descriptions("add")

    assert description == agent.tools["add"].description


def test_invalid_tool_description(agent):
    description = agent.get_tool_descriptions("unknown")

    assert description == "No description available."


def test_valid_tool_description(agent):
    description = agent.get_tool_descriptions("add")

    assert description == agent.tools["add"].description


def test_invalid_tool_description(agent):
    description = agent.get_tool_descriptions("unknown")

    assert description == "No description available."


def test_all_tool_descriptions(agent):
    descriptions = agent.get_tool_descriptions()
    assert "Available tools and their descriptions:\n" in descriptions
    assert "add" in descriptions
    assert "multiply" in descriptions
    assert "divide" in descriptions


def test_base_tool_not_implemented():
    tool = BaseTool("base", "Base tool for testing")

    with pytest.raises(NotImplementedError):
        tool.execute(2, 3)
