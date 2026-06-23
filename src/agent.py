import json
from typing import Callable

from src.data_models import Message, ResponseModel, Role, Thread
from src.language_model import LargeLanguageModel
from src.utils import parse_json_string


class Agent:
    def __init__(
        self,
        llm: LargeLanguageModel,
        name: str | None = None,
        description: str | None = None,
        thread: Thread | None = None,
        tools: list[Callable] | None = None,
        max_loops: int = 5,
    ) -> None:
        self.llm = llm
        self.tools = tools
        self.tools_str = self._set_tools_str()
        self.system_prompt = self._set_system_prompt()
        self.thread = self._set_thread() or thread
        self.name = name
        self.description = description
        self.max_loops = max_loops

    def _set_tools_str(self) -> dict[str, Callable] | None:
        if self.tools:
            return {t.__name__: t for t in self.tools}
        else:
            return None

    def _set_system_prompt(self) -> str:
        sys_msg = """
        You are a helpful assistant. Respond to the user's query as best as possible.
        Respond in valid JSON. Do not add ```json or any other formatting. Only the actual json.
        Always begin your actual answer with curly braces and end with curly braces.
        You always have to provide keys 'response_text' and 'tools', regardless of circumstance.

        You can call the following tools:
            {list_of_tools}

        If the last message in your history is a TOOL response, use the information to answer the question (and set tools to None).

        Example:
            User: Tell me a joke.
            Response: {{"response_text": "Why should you not trust atoms? Because they make up everything!", "tools": {{"tool_name": tool_name, "parameters": [<param1>, <param2> ...] }} }} or None
        """
        list_of_tools = (
            {str(tool.__name__): str(tool.__doc__) for tool in self.tools}
            if self.tools
            else None
        )
        return sys_msg.format(list_of_tools=str(list_of_tools))

    def _set_thread(self) -> Thread:
        thread = Thread(
            message_list=[Message(role=Role.SYSTEM, message=self.system_prompt)]
        )
        return thread

    def invoke(self, prompt: str) -> ResponseModel | None:
        if len(prompt.strip()) < 3:
            raise ValueError("Prompt is too short.")

        user_message = Message(role=Role.USER, message=prompt)

        if self.thread is None:
            raise ValueError("Missing thread.")

        self.thread.message_list.append(user_message)
        counter = 0
        while True:
            counter += 1

            print(" >> Agent loop", counter, "out of max", self.max_loops)

            if counter > self.max_loops:
                break

            conv_history_str = str(
                {msg.role.value: msg.message for msg in self.thread.message_list}
            )

            response = self.llm.get_response(conv_history_str)

            try:
                response_dict = parse_json_string(response["message"]["content"])
                if response_dict is None:
                    raise Exception("Could not parse json string.")
                response_pydantic = ResponseModel.model_validate(response_dict)
            except json.JSONDecodeError as e:
                raise Exception(e)

            if response_pydantic.tools is not None:
                tool = response_pydantic.tools
                print(
                    " >> Calling tool:",
                    tool.tool_name,
                    "with parameters",
                    tool.parameters,
                )
                tool_call_result = None
                if self.tools_str:
                    if isinstance(tool.parameters, list):
                        current_tool = self.tools_str.get(tool.tool_name)
                        if current_tool:
                            tool_call_result = current_tool(*tool.parameters)
                    if isinstance(tool.parameters, dict):
                        current_tool = self.tools_str.get(tool.tool_name)
                        if current_tool:
                            tool_call_result = current_tool(*tool.parameters.values())
                self.thread.message_list.append(
                    Message(
                        role=Role.TOOL,
                        message=f"Result of tool_call {tool.tool_name} is {tool_call_result}",
                    )
                )
            else:
                return response_pydantic

    def __str__(self) -> str:
        return f"Name: '{self.name}'.\nTools: '{self.tools}'"
