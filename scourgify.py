import csv
import sys

def main():
    student = []
    length = len(sys.argv)
    if length > 3:
        sys.exit("Too many command-line arguments")
    if length < 3:
        sys.exit("Too few command-line arguments")
    if (not sys.argv[1].endswith(".csv")) or (not sys.argv[1].endswith(".csv")):
        sys.exit("its not csv file")
    try:
       with open(sys.argv[1]) as old_student, open(sys.argv[2],"w") as new_student:
        reader = csv.DictReader(old_student)
        writer = csv.DictWriter(new_student, fieldnames=["first", "last", "house"])
        writer.writeheader()
        
        for row in reader:
            try:
                last_name, first_name= row["name"].split(",")
                writer.writerow(
                {
                        "first":first_name.strip(),
                        "last":last_name.strip(),
                        "house":row["house"]
                    }
                    )
            except ValueError:
                print(f"Warning: Skipping malformed name in row: {row}",file= sys.stderr )
                continue
    except FileNotFoundError:
        sys.exit(f"Error: Could not read the file '{sys.argv[1]}'. Please check that it exists.")
 
if __name__ == "__main__":
    main()
