import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")

guessed_states = []

#converts 50_states to list
all_states = data.state.to_list()

#check states guess should not exceed 50
while len(guessed_states) < 50:

    answer_state = screen.textinput(
        title=f"{len(guessed_states)}/50 States Correct",
        prompt="What's another state's name?"
    )

    if answer_state == "Exit":
        new_data = pandas.DataFrame(guessed_states)
        #check your score :)
        new_data.to_csv("guessed_states.csv")
        break
    
    #it solves small caps issue 
    answer_state = answer_state.title()


    #check if answer_state is in all_states and not in guessed_states
    if answer_state in all_states and answer_state not in guessed_states:
        #add state to guessed_states
        guessed_states.append(answer_state)

        #check whether if answer_state matches data.state
        state_data = data[data.state == answer_state]

        #create turtle object
        writer = turtle.Turtle()
        writer.hideturtle()
        writer.penup()

        #get x and y coordinates
        x = int(state_data.x.item())
        y = int(state_data.y.item())

        #write state
        writer.goto(x, y)
        writer.write(answer_state, align="center", font=("Arial", 10, "bold"))