from core.chat import Chat


class Cli:
    def __init__(self, chat: Chat):
        self.chat = chat

    def run(self) -> None:
        print("Marketing campaign generator — routing workflow demo")
        print("Type a campaign brief, then refine across turns.")
        print("Ask naturally for a tone change to re-route. Ctrl-C to exit.\n")

        while True:
            try:
                user_input = input("> ").strip()
            except (KeyboardInterrupt, EOFError):
                print()
                break

            if not user_input:
                continue

            try:
                banner, rendered = self.chat.process(user_input)
            except Exception as e:
                print(f"\n[error] {type(e).__name__}: {e}\n")
                continue

            print()
            if banner:
                print(banner)
                print()
            print(rendered)
            print()
