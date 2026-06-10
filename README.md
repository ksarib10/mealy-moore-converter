# Mealy-Moore Converter

A web-based Theory of Automata project that converts a Mealy Machine into its equivalent Moore Machine. The application provides manual transition table input, state diagram generation, machine simulation, and AI-based diagram extraction functionality.

---

## Features

- Convert Mealy Machines into equivalent Moore Machines
- Manual transition table input
- Dynamic row addition and deletion
- Automatic Moore state generation
- Mealy Machine diagram generation
- Moore Machine diagram generation
- Input string simulation
- Modern and responsive user interface
- AI-based Mealy diagram extraction (Gemini Integration)
- Error handling for AI service failures

---

## Technologies Used

### Frontend

- HTML5
- Tailwind CSS
- JavaScript

### Backend

- Python
- Flask

### Libraries

- Graphviz
- Google Generative AI (Gemini)
- Python Dotenv

---

## Project Structure

```text
mealy-moore-converter/
│
├── app.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── sample_mealy_machine.jpeg
│
├── data/
│   ├── mealy.json
│   └── moore.json
│
├── generated/
│   ├── .gitkeep
│   ├── mealy_diagram.png
│   └── moore_diagram.png
│
├── modules/
│   ├── converter.py
│   ├── diagram_generator.py
│   ├── helpers.py
│   ├── image_extractor.py
│   └── simulator.py
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── index.html
│   ├── manual_input.html
│   ├── result.html
│   ├── simulation.html
│   └── upload_input.html
│
└── uploads/
    └── .gitkeep
```

---

## How the System Works

### Manual Input Workflow

1. Enter Mealy Machine transitions manually.
2. Click **Convert Machine**.
3. The system converts the Mealy Machine into an equivalent Moore Machine.
4. Mealy and Moore diagrams are generated automatically.
5. Results are displayed through tables and diagrams.
6. Input strings can be simulated on the machine.

### AI Upload Workflow

1. Upload a Mealy Machine diagram image.
2. Gemini Vision extracts transition information.
3. Extracted transitions are converted into a Moore Machine.
4. State diagrams and transition tables are generated automatically.
5. Users can simulate input strings on the generated machine.

---

## Mealy to Moore Conversion

The conversion process creates Moore states using:

```text
(destination_state, output)
```

For example:

```text
q1_0
q1_1
q2_0
q2_1
```

Each unique combination of destination state and output becomes a separate Moore state.

---

## Diagram Generation

The application automatically generates:

### Mealy Machine Diagram

- States represented as nodes
- Transitions labeled as:

```text
input/output
```

Example:

```text
0/1
1/0
```

### Moore Machine Diagram

- States contain their output values
- Transitions labeled only with inputs

Example:

```text
State: q1_0
Output: 0
```

---

## Simulation

Users can enter an input string such as:

```text
0101
```

The simulator displays:

| Current State | Input | Output | Next State |
|--------------|--------|---------|------------|
| q0 | 0 | 0 | q1 |
| q1 | 1 | 1 | q2 |
| q2 | 0 | 1 | q1 |
| q1 | 1 | 1 | q2 |

Final Output:

```text
0111
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/mealy-moore-converter.git
cd mealy-moore-converter
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## Screens Included

- Home Page
- Manual Input Page
- Upload Diagram Page
- Conversion Results Dashboard
- Generated Diagrams
- Machine Simulation Page

---

## Future Improvements

- Better AI diagram recognition
- PDF export support
- Save and load machine configurations
- Animated simulation visualization
- Support for Moore-to-Mealy conversion
- Additional automata models

---

## Notes

- AI extraction requires a valid Gemini API key.
- Graphviz must be installed and added to the system PATH.
- Generated diagrams are stored inside the `generated/` folder.
- Uploaded images are stored inside the `uploads/` folder.

---

## Author

**Sarib Yar Khan**

Computer Science Student

Theory of Automata Project