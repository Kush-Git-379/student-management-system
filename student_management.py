import csv, os, datetime, time
from termcolor import colored
from prettytable import from_csv, PrettyTable


# --- Font color helpers using termcolor ---
class fontcolor():
    def green(string):  return colored(string, "green",  attrs=['bold'])
    def white(string):  return colored(string, "white",  attrs=['bold'])
    def yellow(string): return colored(string, "yellow", attrs=['bold'])
    def cyan(string):   return colored(string, "cyan",   attrs=['bold'])
    def red(string):    return colored(string, "red",    attrs=['bold'])
    def blue(string):   return colored(string, "blue",   attrs=['bold'])


# --- Symbols ---
class smb:
    WARN  = fontcolor.red(" [-] ")
    DONE  = fontcolor.green(" [+] ")
    INPUT = fontcolor.cyan(" [»] ")
    INFO  = fontcolor.yellow(" [!] ")
    ARROW = fontcolor.cyan(" > ")


banr = '''
             //====\\    ========    //====\\ STUDENT
            ||             ||      ||       INFORMATION
             \\====\\        ||       \\====\\  SYSTEM
                  ||       ||            ||
             \\====//    ========    \\====//
          '''


def banner():
    print(fontcolor.cyan(banr))


class num:
    one   = fontcolor.yellow("[1] ")
    two   = fontcolor.yellow("[2] ")
    three = fontcolor.yellow("[3] ")
    four  = fontcolor.yellow("[4] ")
    five  = fontcolor.yellow("[5] ")
    six   = fontcolor.yellow("[6] ")
    seven = fontcolor.yellow("[7] ")


def border_msg(msg):
    row = len(msg)
    m = ''.join(['        +'] + ['-' * row] + ['+'])
    h = fontcolor.cyan(m)
    result = h + '\n' + fontcolor.cyan("        |") + fontcolor.white(msg) + fontcolor.cyan("|") + '\n' + h
    print(result)


choice_one   = fontcolor.white("Add New Student")
choice_two   = fontcolor.white("View Students")
choice_three = fontcolor.white("Search Student")
choice_four  = fontcolor.white("Update Student")
choice_five  = fontcolor.white("Delete Student")
choice_six   = fontcolor.white("Project Development Team")
choice_seven = fontcolor.white("Quit")


def display_menu():
    banner()
    border_msg(" Welcome To Student Information System ! ")
    print("\n" + smb.ARROW + fontcolor.cyan("CHOOSE AN OPTION :") + "\n")
    print(smb.ARROW + num.one   + choice_one)
    print(smb.ARROW + num.two   + choice_two)
    print(smb.ARROW + num.three + choice_three)
    print(smb.ARROW + num.four  + choice_four)
    print(smb.ARROW + num.five  + choice_five)
    print(smb.ARROW + num.six   + choice_six)
    print(smb.ARROW + num.seven + choice_seven)


raw_database     = 'raw_data.csv'
student_database = 'students.csv'


def clr_scr():
    _ = os.system('clear') if os.name == 'posix' else os.system('cls')


def continue_msg():
    input("\n" + smb.ARROW + fontcolor.cyan("Press Enter To Continue : "))
    clr_scr()


# --- Validation ---
def validate_name(name):
    if not name.replace(" ", "").isalpha():
        print("\n" + smb.WARN + fontcolor.red("Name Is Invalid ! It Should Not Have Digits !"))
        quit()

def validate_class(value):
    valid_classes = ('1','2','3','4','5','6','7','8,','9','10','11','12')
    if value not in valid_classes:
        print("\n" + smb.WARN + fontcolor.red("Invalid Class !"))
        quit()

def validate_rollnum(rollnum):
    try:
        int(rollnum)
    except ValueError:
        print("\n" + smb.WARN + fontcolor.red("Roll Number Must Be A Number !"))
        quit()

def validate_dob(dob):
    try:
        datetime.datetime.strptime(dob, "%d/%m/%Y")
    except:
        print("\n" + smb.WARN + fontcolor.red("Incorrect date ! Valid Format Is (DD/MM/YYYY)"))
        quit()

def validate_sex(sex):
    if sex not in set('mftMFT'):
        print("\n" + smb.WARN + fontcolor.red("Invalid Gender !"))
        quit()

def validate_phonenum(phonenum):
    if len(phonenum) != 10:
        print("\n" + smb.WARN + fontcolor.red("It Must Contain 10 Digits !"))
        quit()
    try:
        int(phonenum)
    except ValueError:
        print("\n" + smb.WARN + fontcolor.red("Phone Number Must Not Contains Letters !"))
        quit()


# --- CRUD Operations ---

def add_student():
    print("\n")
    border_msg(" Add A New Student's Information To Database ")
    print("\n")
    stu_name   = input(smb.DONE + fontcolor.green("Student's Name : "))
    validate_name(stu_name)
    stu_father = input(smb.DONE + fontcolor.green("Father's Name : "))
    validate_name(stu_father)
    stu_class  = input(smb.DONE + fontcolor.green("Class (1-12) : "))
    validate_class(stu_class)
    roll_num   = input(smb.DONE + fontcolor.green("Roll No : "))
    validate_rollnum(roll_num)
    stu_dob    = input(smb.DONE + fontcolor.green("DOB (DD/MM/YYYY) : "))
    validate_dob(stu_dob)
    stu_sex    = input(smb.DONE + fontcolor.green("Sex (M/F/T) : "))
    validate_sex(stu_sex)
    phone_num  = input(smb.DONE + fontcolor.green("Phone No (+91) : "))
    validate_phonenum(phone_num)

    student_data = [stu_name, stu_father, stu_class, roll_num, stu_dob, stu_sex, phone_num]
    header = ['Student', 'Father', 'Class', 'Roll No', 'DOB', 'Sex(M/F/T)', 'Phone']

    with open(raw_database, 'a') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows([student_data])

    # Remove duplicate headers
    inFile  = open(raw_database, 'r')
    outFile = open(student_database, 'w')
    listLines = []
    for line in inFile:
        if line not in listLines:
            outFile.write(line)
            listLines.append(line)
    outFile.close()
    inFile.close()

    try:
        x = PrettyTable()
        x.field_names = header
        x.add_row(student_data)
        print("\n" + smb.DONE + fontcolor.green("Quick Overview :"))
        print(fontcolor.white(str(x)))
        print("\n" + smb.DONE + fontcolor.green("Data Saved Successfully !"))
    except Exception:
        print("\n" + smb.WARN + fontcolor.red("Something Went Wrong !"))
    finally:
        continue_msg()


def view_students():
    print("\n")
    border_msg(" Student's Record In Our Information System ")
    try:
        with open(student_database, "r") as fp:
            file = from_csv(fp)
        print(file)
    except (csv.Error, FileNotFoundError):
        print("\n" + smb.WARN + fontcolor.red("Something Went Wrong ! Check 'students.csv' File !"))
    finally:
        continue_msg()


def search_student():
    print("\n")
    border_msg(" Search For A Student Inside Database ")
    roll = input("\n" + smb.DONE + fontcolor.green("Enter Roll No. To Search : "))
    try:
        fd = open(student_database, "r", encoding="utf-8")
        reader = csv.reader(fd)
        for row in reader:
            if len(row) > 0 and roll == row[3]:
                print("\n")
                print(fontcolor.green("\t----- STUDENT FOUND -----") + "\n")
                print(smb.DONE + fontcolor.green("Student's Name : ") + row[0])
                print(smb.DONE + fontcolor.green("Father's Name : ")  + row[1])
                print(smb.DONE + fontcolor.green("Class : ")          + row[2])
                print(smb.DONE + fontcolor.green("Roll No : ")        + row[3])
                print(smb.DONE + fontcolor.green("DOB : ")            + row[4])
                print(smb.DONE + fontcolor.green("Sex : ")            + row[5])
                print(smb.DONE + fontcolor.green("Phone No : ")       + row[6])
                break
        else:
            print("\n" + smb.WARN + fontcolor.red("Student Not Found In Our Database !!!"))
    except FileNotFoundError:
        print("\n" + smb.WARN + fontcolor.red("No Records To Search !"))
    finally:
        continue_msg()


def update_student():
    print("\n")
    border_msg(" Update Student's Record In Database ")
    roll_num = input("\n" + smb.DONE + fontcolor.green("Enter Roll No. To Update : "))
    try:
        index_student = None
        updated_data  = []
        fe = open(student_database, "r", encoding="utf-8")
        reader  = csv.reader(fe)
        counter = 0
        for row in reader:
            if len(row) > 0 and roll_num == row[3]:
                index_student = counter
                print("\n" + fontcolor.green('\t----- RECORD FOUND -----') + "\n")
                print(smb.DONE + fontcolor.cyan("Student Found At Index =>"), index_student)
                print(smb.DONE + fontcolor.cyan("Student's Name =>"), row[0])
                print("\n")
                new_name   = input(smb.DONE + fontcolor.green("Enter Student's New Name : "))
                validate_name(new_name)
                new_father = input(smb.DONE + fontcolor.green("Enter Father's New Name : "))
                validate_name(new_father)
                new_class  = input(smb.DONE + fontcolor.green("Enter New Class (1-12) : "))
                validate_class(new_class)
                new_roll   = input(smb.DONE + fontcolor.green("Enter New Roll No : "))
                validate_rollnum(new_roll)
                new_dob    = input(smb.DONE + fontcolor.green("Enter New DOB (DD/MM/YYYY) : "))
                validate_dob(new_dob)
                new_sex    = input(smb.DONE + fontcolor.green("Enter New Sex (M/F/T) : "))
                validate_sex(new_sex)
                new_phone  = input(smb.DONE + fontcolor.green("Enter New Phone No (+91) : "))
                validate_phonenum(new_phone)
                updated_data.append([new_name, new_father, new_class, new_roll, new_dob, new_sex, new_phone])
            else:
                updated_data.append(row)
            counter += 1
    except FileNotFoundError:
        print("\n" + smb.WARN + fontcolor.red("No Records To Update !"))

    if index_student is not None:
        with open(student_database, "w", encoding="utf-8") as f:
            csv.writer(f).writerows(updated_data)
        print("\n" + smb.DONE + fontcolor.green("Data Updated Successfully !"))
        continue_msg()
    else:
        print("\n" + smb.WARN + fontcolor.red("Student Not Found In Our Database !!!"))
        continue_msg()


def delete_student():
    border_msg(" Delete Student's Record From Database ")
    roll = input("\n" + smb.WARN + fontcolor.red("Enter Roll No. To Delete : "))
    try:
        student_found = False
        updated_data  = []
        ff = open(student_database, "r", encoding="utf-8")
        for row in csv.reader(ff):
            if len(row) > 0:
                if roll != row[3]:
                    updated_data.append(row)
                else:
                    student_found = True
    except FileNotFoundError:
        print("\n" + smb.WARN + fontcolor.red("No Records To Delete !"))

    if student_found:
        with open(student_database, "w", encoding="utf-8") as f:
            csv.writer(f).writerows(updated_data)
        print("\n" + smb.DONE + fontcolor.green("Roll No. Deleted Successfully"))
    else:
        print("\n" + smb.WARN + fontcolor.red("Roll No. Not Found In Our Database !!!"))
    continue_msg()


def about_us():
    print("\n")
    border_msg(" Project Development Team ")
    z = PrettyTable()
    z.field_names = [fontcolor.green("Team Member"), fontcolor.green("Designation"), fontcolor.green("Standard")]
    z.add_row(['Kush Mehta',   'Head',       'XII'])
    z.add_row(['Ketan Mehta',  'Manager',    'XII'])
    z.add_row(['Himani Mehta', 'Secretary',  'XII'])
    z.add_row(['Sonal Mehta',  'Co-Manager', 'XII'])
    print(z)
    continue_msg()


# --- Main Loop ---
while True:
    display_menu()
    choice = input("\n" + smb.ARROW + fontcolor.cyan("Enter Your Choice : "))
    if   choice == '1': add_student()
    elif choice == '2': view_students()
    elif choice == '3': search_student()
    elif choice == '4': update_student()
    elif choice == '5': delete_student()
    elif choice == '6': about_us()
    elif choice == '7':
        print("\n" + smb.DONE + fontcolor.green("Thanks For Using Our Student Information System"))
        print(smb.WARN + fontcolor.red("Quitting...."))
        time.sleep(2)
        quit()
    else:
        print("\n" + smb.WARN + fontcolor.red("Please, Enter A Valid Input !"))
        break
