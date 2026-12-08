from typing import Dict, Callable, Awaitable

from jd_xiot_core.spec.typedef.operation.action_operation import ActionOperation
from jd_xiot_core.spec.typedef.operation.argument_operation import ArgumentOperation


class ActionInvokerWrapper:
    def __init__(
            self,
            did: str,
            siid: int,
            operator: Callable[[ActionOperation], Awaitable[ActionOperation]],
            context: object
    ):
        self._did = did
        self._siid = siid
        self._operator = operator
        self._context = context

    async def call(self, iid: int, arguments: Dict[int, ArgumentOperation]) -> Dict[int, ArgumentOperation]:
        operation = ActionOperation(did = self._did, siid = self._siid, aiid = iid)
        operation.arguments_in = list(arguments.values())
        operation.context = self._context
        result = await self._operator(operation)
        if result.is_error:
            raise ValueError(f"Invoke Action failed: {result.status}, {result.description}")
        return result.arguments_out