import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)


def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    else:
        return "F"


def analyze(file_path, output_path):
    df = load_data(file_path)

    df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    df["Grade"] = df["Marks"].apply(assign_grade)

    df = df.sort_values(by="Marks", ascending=False)

    passed = df[df["Result"] == "Pass"]
    failed = df[df["Result"] == "Fail"]

    print(f"Total students: {len(df)}")
    print(f"Passed: {len(passed)}")
    print(f"Failed: {len(failed)}")

    df.to_csv(output_path, index=False)
    print(f"Cleaned data exported to {output_path}")


if __name__ == "__main__":
    input_file = "students.csv"
    output_file = "students_cleaned.csv"
    analyze(input_file, output_file)