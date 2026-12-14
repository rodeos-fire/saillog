# === Stage 64: Отмена и повтор ===
# Project: SailLog
import copy


class SailLogStack:
    def __init__(self):
        self._operations = []
        self._undo_stack = []

    def push(self, operation):
        self._operations.append(operation)
        self._undo_stack.append(copy.deepcopy(self._operations))

    def pop(self):
        if self._operations:
            self._operations.pop()
            self._undo_stack.pop()
        return None

    def can_undo(self):
        return len(self._undo_stack) > 0

    def undo(self):
        if self.can_undo():
            self._operations = self._undo_stack.pop()
            return True
        return False

    def redo(self):
        if self._undo_stack:
            self._operations = self._undo_stack.pop() + [self._operations[-1]]
            return True
        return False

    def clear(self):
        self._operations = []
        self._undo_stack = []

    def size(self):
        return len(self._operations)


def stack_operations():
    stack = SailLogStack()
    stack.push("sail_out_1")
    stack.push("tack_1")
    stack.push("sail_out_2")
    stack.pop()
    assert stack.can_undo()
    assert stack.undo()
    assert stack.redo()
    assert not stack.can_undo()
    assert not stack.redo()
    stack.clear()
    assert not stack.can_undo()
    return stack
