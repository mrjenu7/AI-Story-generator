from llm_service import generate_story

print("📖 AI Story Generator")

while True:

    genre = input("\nEnter genre (or 'exit'): ")
    if genre.lower() == "exit":
        break

    characters = input("Enter characters: ")
    idea = input("Enter story idea: ")

    story = generate_story(genre, characters, idea)

    print("\n📚 Story:\n")
    print(story)

    cont = input("\nDo you want to continue story? (yes/no): ")

    if cont.lower() == "yes":
        idea = "Continue the previous story"