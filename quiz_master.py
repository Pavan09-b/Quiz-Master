import os

# =============================
#  Question Class
# =============================
class Question:
    def __init__(self, question_text, options, correct_option):
        self.question_text = question_text
        self.options = options
        self.correct_option = correct_option.upper()

    def is_correct(self, answer):
        return answer.upper() == self.correct_option


# =============================
#  Quiz Class
# =============================
class Quiz:
    def __init__(self, category):
        self.category = category
        self.questions = []
        self.score = 0

    def load_questions(self):
        """Loads questions from file based on category."""
        filepath = os.path.join("questions", f"{self.category}.txt")
        if not os.path.exists(filepath):
            print(f"❌ No question file found for category '{self.category}'.")
            return False

        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read().strip().split("\n\n")

        for block in content:
            lines = block.strip().split("\n")
            if len(lines) < 6:
                continue  # Skip malformed blocks
            question_text = lines[0]
            options = lines[1:5]
            correct_option = lines[5].strip()
            self.questions.append(Question(question_text, options, correct_option))
        return True

    def start_quiz(self):
        print(f"\n🧠 Starting Quiz: {self.category.capitalize()} 🧠")
        print("=" * 50)

        for idx, question in enumerate(self.questions, start=1):
            print(f"\nQ{idx}. {question.question_text}")
            for opt in question.options:
                print(opt)
            answer = input("Your answer (A/B/C/D): ").strip().upper()
            if question.is_correct(answer):
                print("✅ Correct!")
                self.score += 1
            else:
                print(f"❌ Wrong! Correct answer: {question.correct_option}")

        self.show_result()

    def show_result(self):
        total = len(self.questions)
        percentage = (self.score / total) * 100 if total else 0
        print("\n" + "=" * 50)
        print(f"🎯 Your Score: {self.score}/{total}")
        print(f"📊 Percentage: {percentage:.2f}%")

        if percentage == 100:
            feedback = "🏆 Excellent! Perfect Score!"
        elif percentage >= 70:
            feedback = "👍 Great Job!"
        elif percentage >= 40:
            feedback = "🙂 Good effort, keep practicing!"
        else:
            feedback = "💪 Try again, you can do better!"

        print("💬 Feedback:", feedback)
        print("=" * 50)


# =============================
#  QuizManager Class
# =============================
class QuizManager:
    def __init__(self):
        self.categories = self.get_available_categories()

    def get_available_categories(self):
        folder = "questions"
        if not os.path.exists(folder):
            os.makedirs(folder)
        return [file.replace(".txt", "") for file in os.listdir(folder) if file.endswith(".txt")]

    def display_categories(self):
        print("\nAvailable Categories:")
        for idx, cat in enumerate(self.categories, start=1):
            print(f"{idx}. {cat.capitalize()}")

    def start(self):
        print("🎮 Welcome to QuizMaster! 🎮")
        print("=" * 50)

        if not self.categories:
            print("⚠️ No categories available. Please add question files in 'questions/' folder.")
            return

        self.display_categories()
        choice = input("\nChoose a category number: ")

        if not choice.isdigit() or int(choice) not in range(1, len(self.categories) + 1):
            print("❌ Invalid choice. Please restart and select a valid category.")
            return

        category = self.categories[int(choice) - 1]
        quiz = Quiz(category)

        if quiz.load_questions():
            quiz.start_quiz()


# =============================
#  Main Entry Point
# =============================
if __name__ == "__main__":
    manager = QuizManager()
    manager.start()
