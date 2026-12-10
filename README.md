# AirBnB clone - The console

## Description
This is the first step of an AirBnB clone. It defines the objects of the
application (users, states, cities, places, amenities and reviews), saves them
in a JSON file, and lets you manage them from a command line.

## The command interpreter
The command interpreter (the "console") is a small program that waits for you
to type a command, runs it, and waits for the next one.

### How to start it
Interactive mode:

    $ ./console.py
    (hbnb)

Non-interactive mode:

    $ echo "help" | ./console.py

### How to use it
| Command | What it does |
|---|---|
| `create <class>` | Creates an object and prints its id |
| `show <class> <id>` | Prints one object |
| `all [<class>]` | Prints all objects, or all of one class |
| `update <class> <id> <name> "<value>"` | Sets one attribute |
| `destroy <class> <id>` | Deletes one object |
| `help [<command>]` | Explains the commands |
| `quit` or Ctrl+D | Leaves the console |

Classes: `BaseModel`, `User`, `State`, `City`, `Amenity`, `Place`, `Review`.

### Examples
Replace `<id>` with the id printed by `create`.

    (hbnb) create User
    <id>
    (hbnb) update User <id> first_name "Betty"
    (hbnb) show User <id>
    (hbnb) all User
    (hbnb) destroy User <id>
    (hbnb) show User <id>
    ** no instance found **

## Running the tests

    $ python3 -m unittest discover tests

## Authors
See the `AUTHORS` file.
