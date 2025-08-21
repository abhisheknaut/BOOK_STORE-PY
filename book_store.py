# speech_Recognition code,
import win32com.client
a  = win32com.client.Dispatch("SAPI.SpVoice")

# create a list to store books ,
book = []

# command and execution here,
while True:
    print('1 add book')
    print('2 View book')
    print('3 delete book')
    print('4 Exit from store')

    choice = int(input("choose a number from following choices "))
    
    if(choice==1):
        user  =input("Enter a book name : ")
        book.append(user)
        a.speak(f"{book}  is added successfully!!!!!")
    elif(choice ==2):
        if(len(book)==0):
            a.speak("THERE'S NO BOOKS so please add first")
        else:
            for i in book:
                a.speak(i)

    elif(choice==3):
        if(len(book)==0):
            a.speak("oops there is no books")
        else:
            user = input("Enter a boom which would like to delete :  ")
            a.speak(f"{user},is  book ready for delete!")
            a = book.remove(user)
    else:
        a.speak("thanks for visiting here")
        break
