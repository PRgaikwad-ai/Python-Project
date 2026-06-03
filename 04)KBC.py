# Kon banega karodpati Program Day 39
questions = [
["International Literacy Day is observed on", "Sept 8", "Nov 28", "May 2", "Sept 22", "None", 1],

["Which language was used to create fb?", "Python", "French", "JavaScript", "Php", "None", 4],

["The language of  Lakshadeep, a Union Territory of India, is.", "Tamil", "Hindi", "Malaylam", "Telugu", "None", 3],

["In Which group of place the Kumble Mela is held every twelve year?", "Ujjain, Puri, Prayag, Haridwar", "Prayag, Haridwar, Ujjain, Nashik", "Rameshwar, Puri, Badrinath, Dwarika", "Chittakoot, Ujjain, Prayag, Haridwar", "None", 2],

["Bahubali festival is related to", "Islam", "Hinduism", "Buddhism", "jainism", "None", 4],

["Which day is observed as the World Standard Day?", "June 26", "Oct 14", "Nov 15", "Dec 2", "None", 2],

["Which of the following was the theme of the World Red Cross and Red Crescent Day?", "Dignity for all-focus on women", "Dignity for all-focus on Childern", "focus on health for all", "Nourishment for all-focus on childern", "None", 2],

["September 27 is celebrated every year as", "Teachers' Day", "National Integration Day", "World Tourism Day", "International Literacy Day", "None", 3],

["Who is the author of 'Manas Ka-Hans'", "Khushwant Singh", "Prem Chand", "jayshankar Prasad", "Amrit Lal Nagar", "None", 4],

["The death anniversary of which of the following leaders is observed as Martyrs'Day?", "Smt. Indira Gandhi", "PT. Jawaharlal Nehru", "Mahatma Gandhi", "Lal Bahadur Shastri", "None", 3],

["Who is the author of the Meghdoot", "Vishakhadatta", "Valmiki", "Banabhatta", "Kalidas", "None", 4],

["'Good Friday' is observe to commemorate the event of the", "birth of jesus Christ", "birth of St. Peter", "crucification of jesus Christ", "rebirth of jesus christ", "None", 3],

["Who is the author of the book 'Amrit Ki Ore'", "Mukesh Kumar", "Narendra Mohan", "Upendra Nath", "Nirad C. Choudhary", "None", 2],

["Which of the following is observed as Sports Day every year?", "22nd April", "26th July", "29th August", "2nd October", "None", 3],
]
levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 500000]
money = 0
for i in range(0,  len(questions)):
    question = questions[i]
    print(f"Question {question[i]} for Rs. {levels[i]}")
    print(f"a. {question[1]}             b. {question[2]}")
    print(f"c. {question[3]}             d. {question[4]}")
    reply = int(input("Enter your answer (1-4) or 0 to quit: "))
    if (reply == 0):
        break
    if(reply == question[-1]):
        print(f"Correct answer, you have won Rs. {levels[i]}")
        if(i==4):
            money = 10000
        elif (i == 9):
            money = 320000
        elif(i == 14):
            money = 10000000
    else:
        print("Wrong Answer!")
        break