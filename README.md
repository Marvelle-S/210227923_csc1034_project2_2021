# C210227923_csc1034_assessment2
Implementation of a simple contacts application

Overview of the Application:
As stated prior, the application is a simple contacts storage and alteration software which allows for the adding, altering, searching and deleting of contacts stored in a static csv named DATA.csv.
Being built in python 3, it utilises the 'open' method python provides along with tuple and file manipulation throughout.
As the program handled many tuples, I thought it would be beneficial to utilise objects to replicate the records from the csv file.
This provided OOP structure which paired nicely when trying and catching exceptions.
Though I could not find greater purpose for it, i did attempt to make good use of access modifiers when needed such as a global variable when the scope of the variable initially was far too small.
This was all made possible due to OOP and continuous documentation through github.

Assumptions made in building this application:
My main assumption going into the project was that the user's ability to understand what the project does could range greatly.
This led me to create an input system which provides the user with enough communication to where they know exactly what each option given requires and outputs.
Another assumption I made was that python was not infallible and that it could return eerror especially with human error involves; Thus I included as many try/catch structures as I could where needed to make the code run consistently no matter the situation.
File handling and user input are prone to errors if not handled so that was a priority of mine when putting together saving and loading procedures.

How to run the application:
This project can be run by using the Contacts.py functions directly and passing your own objects through however I made another option for a more user-friendly experience.
The file "Inputs_Contacts" can be run as the main in order to be faced with a primitive user interface to which options will be provided in an orderly list.
Differentiating the input functions from the core parts of the project was done in order to allow anyone else using this code freedom in choosing whether they'd use their own user interface or not.
Separating the two has also led to clearer code as the functions are a lot less bulky.

Use Case:
Thought there are many ways to handle data in this project, if the user wants to add daata then they can either input or add.
The difference here being that add would append the data to the bottom fo the csv whereas insert would insert the user created record into an occupied spot in the csv.
Through running the Inputs_Contacts.py file, these can be done through inputing 4 or 5, being add and input respectively; from there the program will as to input data into the fields within a contact.
After that, the DATA csv will be automatically created.