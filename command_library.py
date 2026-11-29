from dataclasses import dataclass


@dataclass
class CommandDefinition:
    name: str
    description: str | None = None
    requires_parameters: bool = False
    example: str | None = None


@dataclass
class ParsedCommand:
    name: str
    parameters: str | None = None


class CommandLibrary:

    def __init__(self, commands: dict[str, CommandDefinition]):
        self.commands = commands

    def parse(self, message: str) -> ParsedCommand:
        parts = message.strip().split(maxsplit=1)

        command = parts[0].lstrip("/").lower()
        parameters = parts[1].strip() if len(parts) > 1 else None

        if command not in self.commands:
            raise ValueError(f"Unknown command: {command}")

        definition = self.commands[command]

        if definition.requires_parameters and not parameters:
            raise ValueError(
                f"Parameters required. Example: {definition.example}"
            )

        return ParsedCommand(
            name=command,
            parameters=parameters
        )
