import csv
from pprint import pprint
import re


def regular(filename):
    contacts_list = []
    try:
        with open(filename, encoding="utf-8") as f:
            rows = csv.reader(f, delimiter=",")
            next(rows)

            for row in rows:

                name_parts = row[0].split(" ", 1)
                lastname = name_parts[0]
                firstname = name_parts[1] if len(name_parts) > 1 else ""

                surname = row[2] if len(row) > 2 else ""


                phone = row[5].strip() if len(row) > 5 and row[5] else ""
                phone = re.sub(r"[()\- ]", "", phone)


                if re.match(r"^\d{10}$", phone):
                    phone = f"+7({phone[:3]})({phone[3:6]})-({phone[6:8]})-({phone[8:10]})"
                elif re.match(r"^\d{11}$", phone):
                    phone = f"+7({phone[1:4]})({phone[4:7]})-({phone[7:9]})-({phone[9:11]})"


                if "доб" in phone:
                    phone_parts = phone.split("доб")
                    phone = phone_parts[0] + "доб." + phone_parts[1]


                new_contact = [
                    lastname,
                    firstname,
                    surname,
                    row[3] if len(row) > 3 else "",
                    row[4] if len(row) > 4 else "",
                    phone,
                    row[6] if len(row) > 6 else ""
                ]
                contacts_list.append(new_contact)


        unique = {}
        for contact in contacts_list:
            key = f"{contact[0]} {contact[1]}"
            if key in unique:
                if contact[5]:
                    unique[key][5] = contact[5]
                if contact[6]:
                    unique[key][6] = contact[6]
            else:
                unique[key] = contact

        return list(unique.values())

    except FileNotFoundError:
        print(f"Ошибка: Файл {filename} не найден!")
        return []
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return []


if __name__ == "__main__":
    filename = "FILE.csv"
    result = regular(filename)
    pprint(result)


    with open("output.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        datawriter.writerows(result)