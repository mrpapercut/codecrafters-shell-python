import pytest # type: ignore

from app.REPL import REPL

class TestREPL:
    repl: REPL

    @pytest.fixture(autouse=True)
    def init_repl(self) -> None:
        self.repl = REPL()

    def test_is_builtin_command(self):
        assert self.repl.is_builtin_command('echo')
        assert self.repl.is_builtin_command('type')
        assert self.repl.is_builtin_command('exit')
        assert not self.repl.is_builtin_command('ls')

    def test_is_executable(self):
        assert self.repl.is_executable('python')
        assert not self.repl.is_executable('ls')
