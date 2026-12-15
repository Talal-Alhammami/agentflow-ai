from agentflow.agent import run_agent


def main():

    print("\nAgentFlow AI - Stage 1")
    print("Type 'exit' to quit.\n")

    while True:

        task = input("You: ").strip()

        if task.lower() in ("exit", "quit"):
            break

        if not task:
            continue

        try:
            answer = run_agent(task)
            print(f"\nAgentFlow:\n{answer}\n")

        except Exception as error:
            print(f"\nERROR: {error}\n")


if __name__ == "__main__":
    main()