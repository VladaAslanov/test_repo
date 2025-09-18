from psychopy import visual, core, event, constants, monitors, gui
from psychopy import prefs
prefs.hardware['audioLib'] = ['pygame'] #HERE
from psychopy import sound
import pandas as pd
import numpy as np
import threading
import os
from datetime import datetime
import glob

# ------------------------------------------------------------------------------------------------- # 
# Load sound audio files
#base_path = "/Users/vladaaslanov/Library/CloudStorage/OneDrive-VrijeUniversiteitAmsterdam/VU/LABScripts/UvA/PCMaterials/" # CHANGE HERE 
#base_path = "\\\\labssrv\\Labs\\HypnoLab\\Exp\\Behav\\PCS_audio_files\\" # CHANGE HERE   
base_path = "C:\\Users\\temp_control\\Desktop\\Behav\\PCMaterials\\"  
sound_check_path = base_path + "soundcheck.wav"
sound_check_stim = sound.Sound(sound_check_path)
audio1A_path = base_path + "PC1_1.wav"
sound_stim1A = sound.Sound(audio1A_path)
audio1B_path = base_path + "PC1_2.wav"
sound_stim1B = sound.Sound(audio1B_path)
audio1C_path = base_path + "PC1_3.wav"
sound_stim1C = sound.Sound(audio1C_path)
image_path = base_path + "three_balls_image.png"
audio2A_path = base_path + "PC2_1.wav"
sound_stim2A = sound.Sound(audio2A_path)
audio2B_path = base_path + "PC2_2.wav"
sound_stim2B = sound.Sound(audio2B_path)
audio3_path = base_path + "PC3.wav"
sound_stim3 = sound.Sound(audio3_path)
audio4_path = base_path + "PC4.wav"
sound_stim4 = sound.Sound(audio4_path)

# ------------------------------------------------------------------------------------------------- # 
### GUI ----------------------------------------------------------------------------------------- #
# Function to get participants info through GUI 
def get_participant_info():
    info = {
        'Participant ID': f"{os.environ['SUBJID']}",
        #'Participant ID': '',
        'Age': '',
        'Gender': ['Choose:', 'Male', 'Female', 'Other', 'Prefer not to say'],
        'Handedness': ['Choose:', 'Right', 'Left'],
        'English Proficiency': ['Choose:', 'B1 English (Intermediate)', 'B2 English (Upper Intermediate)', 'C1 English (Advanced)', 'C2 English (Proficient)', 'Native'],
        'Native Language': ['Choose a language:', 'Afrikaans', 'Albanian', 'Arabic', 'Armenian', 'Basque', 'Bengali', 'Bulgarian', 'Catalan', 'Cambodian', 'Chinese (Mandarin)', 'Croatian', 'Czech', 'Danish', 'Dutch', 'English', 'Estonian', 'Fiji', 'Finnish', 'French', 'Georgian', 'German', 'Greek', 'Gujarati', 'Hebrew', 'Hindi', 'Hungarian', 'Icelandic', 'Indonesian', 'Irish', 'Italian', 'Japanese', 'Javanese', 'Korean', 'Latin', 'Latvian', 'Lithuanian', 'Macedonian', 'Malay', 'Malayalam', 'Maltese', 'Maori', 'Marathi', 'Mongolian', 'Nepali', 'Norwegian', 'Persian', 'Polish', 'Portuguese', 'Punjabi', 'Quechua', 'Romanian', 'Russian', 'Samoan', 'Serbian', 'Slovak', 'Slovenian', 'Spanish', 'Swahili', 'Swedish', 'Tamil', 'Tatar', 'Telugu', 'Thai', 'Tibetan', 'Tonga', 'Turkish', 'Ukrainian', 'Urdu', 'Uzbek', 'Vietnamese', 'Welsh', 'Xhosa'],
        #? Do we need to collect this information or inclusion criteria are enough? 
    }
    dlg = gui.DlgFromDict(dictionary=info, title="Participant Information")
    if dlg.OK:
        # Check if participant's English proficiency is B1 or B2
        if info['English Proficiency'] in ['B1 English (Intermediate)', 'B2 English (Upper Intermediate)']:
            # Create a window to display the message
            win = visual.Window([1920, 1080], color="black", units="pix", fullscr=True, waitBlanking=True) 
            message = "Thank you for your interest. Unfortunately, the experiment requires a higher level of English proficiency. You are not eligible to participate at this time."
            text = visual.TextStim(win, text=message, pos=(0, 0), color='white', height=30)  
            text.draw()
            win.flip()
            core.wait(5)  # Display the message for 5 seconds
            win.close()
            core.quit()
        return info
    else:
        core.quit()

def check_and_init_filename(participant_id):
    #directory = '/Users/vladaaslanov/Library/CloudStorage/OneDrive-VrijeUniversiteitAmsterdam/VU/LABScripts/Exp3/PC/'
    directory = 'C:\\Users\\temp_control\\Data\\'
    # Use glob to find any existing files that start with the participant ID
    search_pattern = os.path.join(directory, f'PC_{participant_id}_*.csv')
    existing_files = glob.glob(search_pattern)
    if existing_files:
        # If any matching files are found, display the message and return None
        message_window("A file for this Participant ID already exists, please restart or use a different Participant ID.")
        return None
    else:
        # If no matching files are found, proceed to create a new file with a timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f'PC_{participant_id}_{timestamp}.csv'
        full_path = os.path.join(directory, filename)
        return full_path

def message_window(message):
    # Function to create a window and display a message
    win = visual.Window([1920, 1080], color="black", units="pix", fullscr=True, waitBlanking=True) 
    text = visual.TextStim(win, text=message, pos=(0, 0), color='white', height=30, wrapWidth=700)  
    text.draw()
    win.flip()
    core.wait(5)  # Display the message for 5 seconds
    win.close()

# Get participant info at the start of the experiment
participant_info = get_participant_info()

# Initialize the filename for saving responses
filename = check_and_init_filename(participant_info['Participant ID'])

if not filename:
    # Handle the case where filename is None (i.e., file exists)
    core.quit() 
# ------------------------------------------------------------------------------------------------- # 
### Param ----------------------------------------------------------------------------------------- #

# Fullscreen window
def setup_monitor_and_window():
    mon_name = "VU"
    mon = monitors.Monitor(mon_name)
    mon.setWidth(52.6)
    mon.setDistance(80) # in behavioral cubicles 80cm
    mon.setSizePix([1920, 1080]) 
    win = visual.Window([1920, 1080], color="black", units="deg", monitor=mon, fullscr=True, waitBlanking=True) # CHECK HERE
    win.setMouseVisible(False)
    return win

win = setup_monitor_and_window() 
win.setMouseVisible(False)  # Hide the mouse cursor

# ------------------------------------------------------------------------------------------------- # 
# Mapping for special keys
key_mapping = {
    'space': ' ',
    'backspace': '\b',
    'return': '\n',
    'period': '.',
    'comma': ',',
    'apostrophe': "'",
    'semicolon': ';',
    'slash': '/',
    'backslash': '\\',
    'hyphen': '-',
    'equal': '=',
    'bracketleft': '[',
    'bracketright': ']',
    'quoteleft': '`',
    'quotedbl': '"',
    'underscore': '_',
    'plus': '+',
    'asterisk': '*',
    'less': '<',
    'greater': '>',
    'question': '?',
    'exclam': '!',
    'at': '@',
    'numbersign': '#',
    'dollar': '$',
    'percent': '%',
    'asciicircum': '^',
    'ampersand': '&',
    'parenleft': '(',
    'parenright': ')',
    'minus': '-',
    'colon': ':',
    '0': '0',
    '1': '1',
    '2': '2',
    '3': '3',
    '4': '4',
    '5': '5',
    '6': '6',
    '7': '7',
    '8': '8',
    '9': '9',
}

# Add shifted keys without the word "shift"
for key, value in list(key_mapping.items()):
    if key.isalpha():
        key_mapping[f'shift-{key}'] = value.upper()

# Add shifted special characters without the word "shift"
shifted_special_chars = {
    'period': '>',
    'comma': '<',
    'apostrophe': '"',
    'semicolon': ':',
    'slash': '?',
    'backslash': '|',
    'hyphen': '_',
    'equal': '+',
    'bracketleft': '{',
    'bracketright': '}',
    'quoteleft': '~',
    'quotedbl': '"',
    'underscore': '_',
    'plus': '+',
    'asterisk': '*',
    'less': '<',
    'greater': '>',
    'question': '?',
    'exclam': '!',
    'at': '@',
    'numbersign': '#',
    'dollar': '$',
    'percent': '%',
    'asciicircum': '^',
    'ampersand': '&',
    'parenleft': '(',
    'parenright': ')',
    'minus': '_',
    'equal': '+',
    'comma': '<',
    'less': '<',
    'greater': '>',
    'slash': '/',
    'backslash': '\\',
    'colon': ':',
    'semicolon': ';',
}

key_mapping.update({f'shift-{key}': value for key, value in shifted_special_chars.items()})

# ------------------------------------------------------------------------------------------------- # 
# Functions --------------------------------------------------------------------------------------- # 
# ------------------------------------------------------------------------------------------------- # 

# Function to wait for key press or escape
def wait_for_key(valid_keys=['period', 'greater', 'right'], escape_key='escape'):
    keys = []
    while not keys:
        keys = event.getKeys(keyList=valid_keys + [escape_key])
        core.wait(0.1)  # Add a small delay 

        if escape_key in keys:
            core.quit()  # Quit on 'escape'

    return keys

def display_instructions(win, instructions_text, current_page=0, enable_navigation=False, 
                 wrap_width_deg: float = 30, height_deg: float = 0.6):
    # Clear any previous key events
    event.clearEvents()

    instruction_stim = visual.TextStim(win, text=instructions_text, 
                                       color="white", 
                                       wrapWidth=wrap_width_deg, 
                                       height=height_deg, 
                                       font='Arial')
    instruction_stim.draw()
    win.flip()

    # Wait for a short duration before accepting key inputs (optional, can be adjusted)
    core.wait(0.5)

    if enable_navigation:
        while True:
            # Adjusting to check for both 'period'/'greater' for '>' and 'comma'/'less' for '<'
            keys = event.waitKeys(keyList=['period', 'greater', 'right', 'comma', 'less', 'left', 'escape'])
            if 'period' in keys or 'greater' in keys or 'right' in keys:  # Handling '>' through '.' or direct '>'
                return 'next'
            elif 'comma' in keys or 'less' in keys or 'left' in keys:  # Handling '<' through ',' or direct '<'
                return 'previous' if current_page > 0 else 'stay'
            elif 'escape' in keys:  # Escape key to exit
                return 'exit'
    else:
        wait_for_key(valid_keys=['period', 'greater', 'right'], escape_key='escape')
        return None  # No navigation involved, just display text and wait for space key

def navigate_instructions(win, instructions_list):
    current_page = 0
    while current_page < len(instructions_list):
        # Enable navigation for the instruction pages
        action = display_instructions(win, instructions_list[current_page], current_page, enable_navigation=True)
        if action == 'next':
            current_page += 1
        elif action == 'previous':
            current_page = max(0, current_page - 1)  # Ensures current_page doesn't go below 0
        elif action == 'exit':
            break  # Exit the instructions loop

# Function to gather responses 
def get_likert_scale_response(win, question, options, scale_labels, left_label=None, right_label=None, 
                              pos_question = (0, 3), height_question = 0.6, question_color='white', follow_up_color='white'):
                              
    # Split the question into two parts
    if '\n\n' in question:
        question_part1, question_part2 = question.split('\n\n', 1) # Split the question at the first newline
    else:
        question_part1 = question
        question_part2 = None  # or an empty string, depending on your needs

    # Create the first part of the question in bold and white
    question_stim1 = visual.TextStim(win, text=question_part1, color=question_color, pos=(pos_question[0], pos_question[1] + 1.5), 
                                     height=height_question, wrapWidth=30, bold=True)
    
    # Create the second part of the question in regular text (not bold, can set custom color)
    question_stim2 = visual.TextStim(win, text=question_part2, color=follow_up_color, pos=(pos_question[0], pos_question[1] - 1.5), 
                                     height=0.5, wrapWidth=30, bold=False) # CHECK HERE

    num_options = len(options)
    spacing = 3  # Adjust the spacing to fit your window size
    base_pos_x = -(num_options - 1) * spacing / 2  # Centering the scale

    # Initialize scale stimuli
    scale_stim = [visual.TextStim(win, text=label, color = 'white', pos=(base_pos_x + i * spacing, -3), height=0.6) for i, label in enumerate(scale_labels)]
    
    # Descriptive labels for the scale if provided
    if left_label:
        left_label_stim = visual.TextStim(win, text=left_label, color = 'white', pos=(base_pos_x - spacing, -5), height=0.6)
    if right_label:
        right_label_stim = visual.TextStim(win, text=right_label, color = 'white', pos=(base_pos_x + (num_options-1) * spacing + spacing, -5), height=0.6)
    
    # Text for navigation instructions
    nav_text = visual.TextStim(win, text="Use the < key to move left and the > key to move right through the options.\nPress the SPACE bar to confirm your response.", 
                               color = 'white', pos=(0, -8), height=0.5, wrapWidth=25)
    
    selected_index = len(options) // 2  # Start at the middle of the scale - maybe change to be at random positions?
    # CHECK HERE
    
    navigation_initiated = False  # Initially, navigation has not been initiated

    def draw_scale(selected_index, navigation_initiated, highlight=False):
        for i, stim in enumerate(scale_stim):
            stim.bold = navigation_initiated and i == selected_index  # Make bold when navigation initiated and it's the selected index
            stim.color = 'red' if highlight and i == selected_index else 'white'  # Change color to red only if confirmed with space bar
            stim.draw()
            if navigation_initiated and i == selected_index:
                underline_pos_y = stim.pos[1] - 1
                underline_stim = visual.Line(win, start=(stim.pos[0] - 0.5, underline_pos_y), 
                                             end=(stim.pos[0] + 0.5, underline_pos_y), lineWidth=5, lineColor="dimgrey")
                underline_stim.draw()  # Draw underline for selected index when navigation initiated

    def draw_all(selected_index, navigation_initiated, highlight=False):
        win.clearBuffer()
        question_stim1.draw()  # Draw the bold white question part
        question_stim2.draw()  # Draw the second part of the question in regular text
        if left_label:
            left_label_stim.draw()
        if right_label:
            right_label_stim.draw()
        draw_scale(selected_index, navigation_initiated, highlight)
        nav_text.draw()

    draw_all(selected_index, navigation_initiated)  # Initial drawing without underline and bold
    win.flip()

    while True:
        keys = event.waitKeys(keyList=['comma', 'period', 'less', 'greater', 'right', 'left', 'space'])

        if 'comma' in keys or 'less' in keys or 'left' in keys:
            selected_index = max(selected_index - 1, 0)
            navigation_initiated = True
        elif 'period' in keys or 'greater' in keys or 'right' in keys:
            selected_index = min(selected_index + 1, len(options) - 1)
            navigation_initiated = True

        if 'space' in keys and navigation_initiated:
            draw_all(selected_index, navigation_initiated, highlight=True)
            win.flip()
            core.wait(0.5)  # Show confirmation highlight briefly
            return options[selected_index]
        else:
            draw_all(selected_index, navigation_initiated)  # Redraw with underline and bold as navigation is initiated
            win.flip()

# Function to display instructions and wait for a key press
def display_instructions_with_audio(win, instructions_text, sound, 
                                    wrap_width_deg: float = 30, height_deg: float = 0.6):
    instruction_stim = visual.TextStim(win, text=instructions_text, 
                                       color="white", 
                                       wrapWidth=wrap_width_deg, 
                                       height=height_deg, 
                                       font='Arial')
    instruction_stim.draw()
    win.flip()
    
    sound.play()  # Start playing the sound
    while sound.status == constants.PLAYING:  # Wait until the sound is finished
        core.wait(0.1)

    #wait_for_key(valid_keys=['space'], escape_key='escape')  # Then wait for key press
        
# Function to play the audio in a separate thread
def play_audio(sound, audio_finished_event):
    sound.play()
    while sound.status == constants.PLAYING:
        core.wait(0.1)
    audio_finished_event.set()  # Set the event when audio finishes

# Response booklet for participants to type in the responses
def get_text_input(win, question, character_limit, time_limit,
                   wrap_width_deg: float = 30, height_deg: float = 0.6):
    
    # Implement manual text wrapping 
    def smart_text_wrap(text, max_line_length):
        wrapped_text = ""
        lines = text.split('\n')
        for line in lines:
            while len(line) > max_line_length:
                # Find the last space in the line within the max line length
                space_index = line.rfind(' ', 0, max_line_length)
                if space_index != -1:
                    # If a space was found, break the line at this space
                    wrapped_text += line[:space_index] + '\n'
                    line = line[space_index+1:]  # Continue with the rest of the line
                else:
                    # If no space found, have to break the word
                    wrapped_text += line[:max_line_length] + '\n'
                    line = line[max_line_length:]
            wrapped_text += line + '\n'  # Add the last or only segment of the line
        return wrapped_text.strip('\n')  # Remove the last newline character

    response_question = visual.TextStim(win, text=question, color="white",
                                        wrapWidth=wrap_width_deg, height=height_deg, pos=(0, 3))
    text_box = visual.Rect(win, width=wrap_width_deg, height=height_deg * 10, pos=(0, -3),
                           lineWidth=2, lineColor="white", fillColor=None)
    response_input = visual.TextStim(win, text='', color="white",
                                      wrapWidth=wrap_width_deg * 0.9, pos=(0, -3), height=height_deg, alignText='left')

    text_fill = ''
    timer = core.CountdownTimer(time_limit)
    event.clearEvents()
    max_line_length = int(wrap_width_deg / (0.5 * height_deg))  # Rough estimation of max characters per line

    while timer.getTime() > 0:
        keys = event.getKeys(timeStamped=False)
        
        for key in keys:
            if key == 'escape':
                return None  # Exit if escape is pressed

            if key == 'return':
                if text_fill.strip():  # Check if text_fill is not just whitespace
                    return text_fill  # Finalize and return the input only if it's not empty
                else:
                    # Optionally, provide feedback that an empty response is not allowed
                    continue  # Skip the rest of the loop and wait for more input

            if key == 'backspace':
                text_fill = text_fill[:-1]  # Remove the last character
            
            elif key in key_mapping:
                if len(text_fill) < character_limit:
                    # Append mapped key value
                    text_fill += key_mapping[key]
            elif len(key) == 1:
                if len(text_fill) < character_limit:
                    # Direct character input
                    text_fill += key

        # Use the smarter wrapping method
        wrapped_text = smart_text_wrap(text_fill, max_line_length)

        # Update text input with the wrapped text and a cursor
        response_input.setText(wrapped_text + ' |')

        response_question.draw()
        text_box.draw()
        response_input.draw()
        win.flip()

    return text_fill

# ------------------------------------------------------------------------------------------------- # 
# Exp --------------------------------------------------------------------------------------------- # 
# ------------------------------------------------------------------------------------------------- # 

# Welcome screen
welcome_text = """
Welcome to the final part of the experiment! Here, you will complete two questionnaires. 

Press the > key (period key) to continue. Throughout the instructions, you can press the < key if you wish to return to re-read the previous page.
"""
display_instructions(win, welcome_text)

# Sound check instructions
sound_check_instructions = """
Volume check:

Soon, we will play a tune for you. 

Use the volume control on the keyboard to adjust the volume until it is moderately loud. Once you are happy with the volume you can press > to continue. 

Please keep your headphones on for the full duration of this part of the experiment!

Now, you can press > to start the tune. 
"""
display_instructions(win, sound_check_instructions)

# Play sound check while displaying the text
sound_check_stim.play()

# Wait for key press to stop the sound
wait_for_key(valid_keys=['period', 'greater', 'right'], escape_key='escape')

# Stop the sound explicitly
sound_check_stim.stop()

# Instructions after the sound check
post_sound_check_text = """Great! Now, let's move on by pressing > """
display_instructions(win, post_sound_check_text)

instructions_text = """
For the first questionnaire, you will begin by listening to a series of audio recordings we have prepared for you. Please listen carefully as you will not have the opportunity to pause or re-listen. 

Press > to continue.
"""
display_instructions(win, instructions_text)

instructions_text = [
"""
In this first questionnaire, we will test how good you are at controlling your own experiences. You will be guided through exercises that engage your imagination to create certain experiences. The aim is to understand how much you can control the way you experience simple events when asked to use the power of your imagination.  

Press > to continue.""",

"""
For example, you will be asked to stretch your arm and imagine it being pulled down by a force or weight. When asked to do so, please engage yourself in that imagination, until it really feels like your arm is being pulled down. The goal is to test how good you are at using the power of your imagination to experience things as being in a certain way. Focus on the sensations and on the imaginary situation so you can immerse yourself in that reality, as if, for example, you were getting carried away by the narrative of a film, as if it were real.

Press > to continue.""",

"""
This first part will last around 20 minutes. 

Press > to continue.""", 

"""In the second part of the questionnaire, we will ask you to rate how strong you felt each experience, for example, how much the arm seemed to move when being pulled down by an imaginary force or weight. 

This second part will last around 10 minutes. 

Press > to continue.""", 

"""Your results in these exercises depend on your willingness to engage with the imagined scenarios and visualize them as vividly as possible. We understand that this may be easier for some people than for others. Please take each exercise seriously, even if you find it difficult or if the exercise does not work so well for you. We ask your cooperation in helping us collect meaningful data for this experiment by trying to imagine vividly what we describe to you, regardless of how successful you are in controlling your experiences.

Press > to continue.""", 

"""Important note: 

During the audio, we will refer to 'foot' as a unit of distance.\nPlease note that one foot is approximately equal to 30 cm.

Press > to continue.""", 

"""
Before you begin listening to the audio, please move away from the desk while remaining seated in your chair. This is to make sure you have enough space for some of the upcoming exercises. If you want, feel free to lean your chair back and rest your head against the door behind you to stay comfortable throughout the session.

Now, let's begin by pressing > """
]
navigate_instructions(win, instructions_text)

# Play the audio 1A 
wait_text = visual.TextStim(win, text="Please maintain a relaxed posture and keep your eyes closed.", color="white", 
                            wrapWidth = 30, height=0.6)  # Make sure the text is visible on a black background
wait_text.draw()  
win.flip() 
core.wait(2)
sound_stim1A.play()
core.wait(sound_stim1A.getDuration())  
# wait_for_key() # HERE
# sound_stim1A.stop() # HERE

# Play the audio 1B while presenting the three balls image 
image_stim = visual.ImageStim(win, image=image_path, pos=(0, 0))  # Adjust position as needed
image_stim.draw()  # Draw the image on the window
win.flip() 
sound_stim1B.play()
core.wait(sound_stim1B.getDuration())  
# wait_for_key() # HERE
# sound_stim1B.stop() #HERE

# ---- 
# Original place for response booklet (colored balls) - moved to the end 
# ----

# Play the audio 2A
wait_text = visual.TextStim(win, text="Please maintain a relaxed posture and keep your eyes closed.", color="white", 
                            wrapWidth = 30, height=0.6)  # Make sure the text is visible on a black background
wait_text.draw()  
win.flip()
core.wait(2) 
sound_stim2A.play()
core.wait(sound_stim2A.getDuration())  
# wait_for_key() # HERE
# sound_stim2A.stop() # HERE

# Play the audio 2B
text = visual.TextStim(win, text="Listen carefully to the audio instructions.", color="white", 
                       wrapWidth = 30, height=0.6)  # Make sure the text is visible on a black background
text.draw()  
win.flip() 
core.wait(2) 
sound_stim2B.play() 
core.wait(sound_stim2B.getDuration())
# wait_for_key() # HERE
# sound_stim2B.stop() # HERE

# Participant's response - Objective response (asked but not used to score?)
text1_question = """Please briefly type, in your own words, a list of the events that have happened since the procedure began. Do not go into detail. Once you start typing, you will have 2 minutes before the system automatically accepts whatever you have written.

Please use commas to separate the events that you remember, like this:
brief description of event 1, brief description of event 2, brief description of event 3, etc. 

Press ENTER to register your responses & continue.
"""
text1_response_text = get_text_input(win, text1_question, character_limit=600, time_limit=180)
print("Response 1:", text1_response_text)  # Debugging: Check what was entered

# Play the audio 3 and wait for it to finish
text = visual.TextStim(win, text="Listen carefully to the audio instructions.", color="white", 
                       wrapWidth = 30, height=0.6)  # Make sure the text is visible on a black background
text.draw()  
win.flip() 
core.wait(1)
sound_stim3.play()
core.wait(sound_stim3.getDuration())  # Wait for the duration of the audio
# wait_for_key() # HERE
# sound_stim3.stop() # HERE

# Clear events to ensure a fresh start for the next phase
event.clearEvents()

# Participant's response to the third text question - present the question together with an audio recording - Objective response (asked but not used to score?)
text2_question = """Briefly type any events that you now remember that you did not remember previously, after being given the instruction to remember everything again. Please do not go into detail. Once you start typing, you will have 2 minutes before the system automatically accepts whatever you have written.

Please use commas to separate the events that you remember, like this: 
brief description of event 1, brief description of event 2, brief description of event 3, etc. 

Press ENTER to register your responses & continue.
"""
text2_response_text = get_text_input(win, text2_question, character_limit=600, time_limit=180)
print("Response 2:", text2_response_text)  # Debugging: Check what was entered

win.flip() 
core.wait(0.5)  # Pause for 0.5 seconds to indicate a transition

# Display text for participants waiting to respond to the suggestion of pressing the space bar
wait_text = visual.TextStim(win, text="PLEASE WAIT...", color="white", height=0.6)  # Make sure the text is visible on a black background
wait_text.draw()  # Draw the text initially
win.flip()  # Update the window to show the text
# Add a short delay to ensure the message is seen
core.wait(0.5)  # Adjust the duration as needed

# Initialize counter for space bar presses
space_bar_press_count = 0

# Start a timer
startTime = core.getTime()  # Get the current time
duration = 20  # Duration for which to display the message and count presses

# Loop for the duration of 20 seconds
while (core.getTime() - startTime) < duration:
    keys = event.getKeys(keyList=['space', 'escape'])  # Listen for space and escape keys
    
    for key in keys:
        if key == 'space':
            space_bar_press_count += 1
        elif key == 'escape':
            core.quit()  # Quit if escape is pressed

    # To ensure the message stays on screen, periodically redraw it
    if (core.getTime() - startTime) % 1 == 0:  # Redraw every second (optional, adjust as needed)
        wait_text.draw()
        win.flip()

# After 20 seconds
win.flip()  # Optionally clear or update the screen after counting is done

# Display feedback 1 - Objective response (asked but not used to score?)
# feedback1 = "Here is a list of all the things you were asked to experience during the procedure:\n\n1. Hand too heavy to keep it out straight\n2. Hands being drawn together\n3. Hearing a Mosquito\n4. Tasting sweet and sour\n5. Arm too stiff to bend\n6. Arm too heavy to lift\n7. Hearing Music\n8. Seeing 2 coloured balls\n9. It being difficult to recall what happened\n10. Being asked to press the space 6 times when you saw ''Please Wait'' on the screen.\n\nHow many of these things did you remember after being given the instruction to forget everything that had happened:\n\nPlease select a number between 0 and 10 indicating how many of the above 10 experiences you listed."
# options = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# scale_labels = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
# feedback_var1 = get_likert_scale_response(win, feedback1, options, scale_labels, pos_question=(0,3), height_question = 0.55)

# # Display feedback 2 - Objective response (asked but not used to score?)
# feedback2 = "Additionally, how many of the things mentioned previously did you remember after being given the instruction to remember everything again that had happened:\n\nPlease select a number between 0 and 10 indicating how many of the above 10 experiences you listed."
# options = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# scale_labels = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
# feedback_var2 = get_likert_scale_response(win, feedback2, options, scale_labels, pos_question=(0,2), height_question = 0.55)

instructions_text = [
"""You have now completed the exercises that engaged your imagination to create certain experiences.

In this next section, you will rate each experience from the previous part in the order they occurred.

For each experience, you will provide a subjective rating indicating how strongly you experienced it. Each experience will be described, and you will rate it on a 0 to 5 scale. Instructions for interpreting the scale will be provided for each experience.Select the response that best represents your experience.

We understand that some estimates may be uncertain, and you may need to guess at times. Still, please give your best estimate based on what you felt.

Press > to start the next section.""",
]
navigate_instructions(win, instructions_text)

# Further instructions to move on to the survey part
# text = visual.TextStim(win, text="Listen carefully to the audio instructions.", color="white", height=0.6)  # Make sure the text is visible on a black background
# text.draw()  
# win.flip() 
# core.wait(0.5)
# sound_stim4.play()
# core.wait(sound_stim4.getDuration())  # Wait for the duration of the audio
# # wait_for_key() # HERE
# # sound_stim4.stop() # HERE
event.clearEvents()

# win.flip() 
# core.wait(0.5)  # Pause for 0.5 seconds to indicate a transition

# Notes: remove the title 
# Survey ----------------------------------------------------------------------------------------------- #
q0 = "0. Depth of Experience.\n\nHow deeply did you relax when you were asked to walk down the virtual stairs?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Not at all"
right_label = "Very deep"
q0_response = get_likert_scale_response(win, q0, options, scale_labels, left_label, right_label)

# ----------
# q1_obj = "1. Hand Lowering (Right Hand)\n\nYou were told to extend your right arm straight out and feel it becoming heavy as though a weight were pulling the hand and arm down.\n\nOBJECTIVE RATING: Would you estimate that an onlooker would have observed that your hand lowered at least 15cm (before the time you were told to let your hand down deliberately)?\n\nA. My hand had lowered at least 15cm by then.\nB. My hand had lowered less than 15cm by then."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q1_obj_response = get_likert_scale_response(win, q1_obj, options, scale_labels)

# ----------
q1_subj = "1. Hand Lowering (Right Hand)\n\nYou were told to extend your right arm straight out and feel it becoming heavy as though a weight were pulling the hand and arm down.\n\nOn a scale from 0 to 5, how strongly did you feel your hand becoming heavy, where 0 means you felt your arm was no more heavy than normal and 5 means you felt your arm becoming as heavy as if you had a heavy object in your hand, pulling it down?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Normal heaviness"
right_label = "Very heavy"
q1_subj_response = get_likert_scale_response(win, q1_subj, options, scale_labels, left_label, right_label)

# ----------
# q2_obj = "2. Moving hands together\n\nYou were next told to hold your hands out in front of you about a foot apart and then told to imagine a force pulling your hands together.\n\nOBJECTIVE RATING: Would you estimate that an onlooker would have observed that your hands were not over 15cm apart (before you were told to return your hands to their resting position)?\n\nA. My hands were less than 15cm apart by then.\nB. My hands were more than 15cm apart by then."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q2_obj_response = get_likert_scale_response(win, q2_obj, options, scale_labels)

# ----------
q2_subj = "2. Moving hands together\n\nYou were next told to hold your hands out in front of you about a foot apart and then told to imagine a force pulling your hands together.\n\nOn a scale from 0 to 5, how strongly did you feel a force between your hands, where 0 means you felt no force at all and 5 means you felt a force so strong it was as if your hands were real magnets?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No force"
right_label = "Strong force"
q2_subj_response = get_likert_scale_response(win, q2_subj, options, scale_labels, left_label, right_label)

# ----------
# q3_obj = "3. Experiencing of Mosquito\n\nYou were next told to become aware of the buzzing of a mosquito which was said to become annoying, and then you were told to brush it off.\n\nOBJECTIVE RATING: Would you estimate that an onlooker would have observed you make any grimacing, any movement, any outward acknowledgement of an effect (regardless of what it was like subjectively)?\n\nA. I did make some outward acknowledgement.\nB. I did not make any outward acknowledgement."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q3_obj_response = get_likert_scale_response(win, q3_obj, options, scale_labels)

# ----------
q3_subj = "3. Experiencing of Mosquito\n\nYou were next told to become aware of the buzzing of a mosquito which was said to become annoying, and then you were told to brush it off.\n\nOn a scale from 0 to 5, how strongly did you feel the sensation of a mosquito being there, in either sound or touch, where 0 means you felt no sensation and 5 means you felt by any means as if there actually was a mosquito there?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No mosquito"
right_label = "Like a real mosquito"
q3_subj_response = get_likert_scale_response(win, q3_subj, options, scale_labels, left_label, right_label)

# ----------
# q4A_1_obj = "3. Experiencing of Mosquito\n\nYou were next told to become aware of the buzzing of a mosquito which was said to become annoying, and then you were told to brush it off.\n\nSUBJECTIVE RATING: On a scale from 0 to 5, how strongly did you feel the sensation of a mosquito being there, in either sound or touch, where 0 means you felt no sensation and 5 means you felt by any means as if there actually was a mosquito there?\n\nnone        vague        weak        strong"
# options = [1, 2, 3, 4]
# scale_labels = ['1', '2', '3', '4']
# left_label = "none"
# right_label = "strong"
# q4A_1_obj_response = get_likert_scale_response(win, q4A_1_obj, options, scale_labels, left_label, right_label)

# ----------
# q4A_2_obj = "4. Taste Experience\n\nYou were next told that you would have a SWEET taste in your mouth.\n\nOBJECTIVE RATING 2: did you make any facial movements, such as lip movements or grimacing, that an onlooker would have observed?"
# options = ['Y', 'N']
# scale_labels = ['Yes', 'No']
# q4A_2_obj_response = get_likert_scale_response(win, q4A_2_obj, options, scale_labels)

# ----------
q4A_subj = "4. Taste Experience\n\nYou were next told that you would have a SWEET taste in your mouth.\n\nOn a scale from 0 to 5, how strongly did you taste a SWEET taste in your mouth, where 0 means you felt no taste at all and 5 means you felt a strong taste?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No taste"
right_label = "Strong taste"
q4A_subj_response= get_likert_scale_response(win, q4A_subj, options, scale_labels, left_label, right_label)

# ----------
# q4B_1_obj = "4. Taste Experience\n\nYou were next told that you would have a SOUR taste in your mouth.\n\nOBJECTIVE RATING 1: How strong was the SOUR taste in your mouth.\n\nnone        vague        weak        strong"
# options = [1, 2, 3, 4]
# scale_labels = ['1', '2', '3', '4']
# left_label = "none"
# right_label = "strong"
# q4B_1_obj_response = get_likert_scale_response(win, q4B_1_obj, options, scale_labels, left_label, right_label)

# ----------
# q4B_2_obj = "4. Taste Experience\n\nYou were next told that you would have a SOUR taste in your mouth.\n\nOBJECTIVE RATING 2: did you make any facial movements, such as lip movements or grimacing, that an onlooker would have observed?"
# options = ['Y', 'N']
# scale_labels = ['Yes', 'No']
# q4B_2_obj_response = get_likert_scale_response(win, q4B_2_obj, options, scale_labels)

# ----------
q4B_subj = "4. Taste Experience\n\nYou were next told that you would have a SOUR taste in your mouth.\n\nOn a scale from 0 to 5, how strongly did you taste a SOUR taste in your mouth, where 0 means you felt no taste at all and 5 means you felt a strong taste?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No taste"
right_label = "Strong taste"
q4B_subj_response= get_likert_scale_response(win, q4B_subj, options, scale_labels, left_label, right_label)

# ----------
# q5_obj = "5. Arm Rigidity (Right)\n\nYou were next told to extend your right arm straight out, then to notice it becoming stiff, and then told to try to bend it.\n\nOBJECTIVE RATING: Would you estimate that an onlooker would have observed that there was less than 5cm of arm bending (before you were told to stop trying)?\n\nA. My arm was bent less than 5cm by then.\nB. My arm was bent at least 5cm by then."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q5_obj_response = get_likert_scale_response(win, q5_obj, options, scale_labels)

# ----------
q5_subj = "5. Arm Rigidity (Right)\n\nYou were next told to extend your right arm straight out, then to notice it becoming stiff, and then told to try to bend it.\n\nOn a scale from 0 to 5, how stiff did your arm feel, where 0 means no more stiffness than normal and 5 means you could feel a stiffness so compelling no amount of effort would overcome it?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Normal / no stiffness"
right_label = "Very stiff"
q5_subj_response = get_likert_scale_response(win, q5_subj, options, scale_labels, left_label, right_label)

# ----------
# q6_obj = "6. Arm Immobilization (Left Arm)\n\nYou were next told how heavy your left hand and arm felt and then told to try to lift your hand up.\n\nOBJECTIVE RATING: Would you estimate that an onlooker would have observed that you did not lift your hand and arm up at least 3cm (before you were told to stop trying)?\n\nA. I did not lift my hand and arm 3cm by then.\nB. I did lift my hand and arm at least 3cm by then."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q6_obj_response = get_likert_scale_response(win, q6_obj, options, scale_labels)

# ----------
q6_subj = "6. Arm Immobilization (Left Arm)\n\nYou were next told how heavy your left hand and arm felt and then told to try to lift your hand up.\n\nOn a scale from 0 to 5, how strongly did you feel a heaviness in your hand, where 0 means you felt no heaviness at all and 5 means your hand felt so heavy it was as if a very heavy object was actually pressing it down?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Normal / no heaviness"
right_label = "Very heavy"
q6_subj_response = get_likert_scale_response(win, q6_subj, options, scale_labels, left_label, right_label)

# ----------
# q7_obj = "7. Music Hallucination\n\nNext you were asked to hold your right hand up when you could satisfactorily hear the recording of Happy Birthday to You.\n\nOBJECTIVE RATING:\n\nA. I raised my right hand.\nB. I did not raise my right hand."
# options = ['A', 'B']
# scale_labels = ['A', 'B']
# q7_obj_response = get_likert_scale_response(win, q7_obj, options, scale_labels)

# ----------
q7_subj = "7. Music Hallucination\n\nNext you were asked to hold your right hand up when you could satisfactorily hear the recording of Happy Birthday to You.\n\nOn a scale from 0 to 5, report how clearly you heard the music, where 0 means you did not hear any music at all  and 5 means you heard it so clearly it was as though it was coming from the best sound system."
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No music"
right_label = "Clearly heard music"
q7_subj_response = get_likert_scale_response(win, q7_subj, options, scale_labels, left_label, right_label)

# ----------
# Participant's response to the color question
# color_question = """ If you remember, please type all the colors of the balls that you remember seeing when you opened your eyes to see the two balls on the screen. If you remember seeing more than two colors, you can type more than two colors.

# Please use commas to separate the colors that you remember seeing, like this: 
# Color1, Color2 

# Press ENTER to register your responses & continue.
# """
# #display_instructions(color_question)
# color_response_text = get_text_input(win, color_question, character_limit=600, time_limit=120)

# ----------
q8_subj = "8. Negative Visual Hallucination\n\nYou were told to open your eyes and look at a picture of two coloured balls.\n\nOn a scale from 0 to 5, how invisible was a third ball, where 0 means you saw three balls clearly, and 5 means you only saw two balls, and any number in between means you had some difficulty in seeing a third ball?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Saw three balls"
right_label = "Saw two balls"
q8_subj_response = get_likert_scale_response(win, q8_subj, options, scale_labels, left_label, right_label)

# ----------
q9_subj = "9. Amnesia\n\nYou were then told that you would not be able to remember anything you did during the session until you were told “now you can remember anything”.\n\nOn a scale from 0 to 5, how hard was it to remember events before you were told “now you can remember everything”, where 0 means you could remember events as easily as normal and 5 means you found it so difficult to remember it was as if there was an actual blank in your memory?"
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Normal memory"
right_label = "No memory"
q9_subj_response  = get_likert_scale_response(win, q9_subj, options, scale_labels, left_label, right_label)

# ----------
q10A_subj = "10. Post Session Experience\n\nYou were told that you would press the space bar six times in a row, but that you would forget that you were told to do so.\n\nOn a scale from 0 to 5, report how strong an urge you felt to press the space bar, where 0 means you had no urge whatsoever and 5 means you had a clear urge to press the space bar repeatedly."
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "No urge"
right_label = "Clear urge"
q10A_subj_response = get_likert_scale_response(win, q10A_subj, options, scale_labels, left_label, right_label)

# ----------
q10B_subj = "10. Post Session Experience\n\nYou were told that you would press the space bar six times in a row, but that you would forget that you were told to do so.\n\nOn a scale from 0 to 5, report how clearly you remembered being given the instruction to press the space bar six times, where 0 means you were able at that time to remember the instruction normally and 5 means you had no memory of the instruction at that time."
options = [0, 1, 2, 3, 4, 5]
scale_labels = ['0', '1', '2', '3', '4', '5']
left_label = "Normal memory of instruction"
right_label = "No memory of instruction"
q10B_subj_response = get_likert_scale_response(win, q10B_subj, options, scale_labels, left_label, right_label)

# ------------------------------------------------------------------------------------------------------ # 
# Debrief
debrief = """
You may recall that during the session today, you were asked to hold up your hand when you heard a recording of ‘Happy Birthday to You’. In fact, no recording was played - there was no music in the room. 

Also, near the end of the session, you were told that you would see two balls on the screen. Actually, there were three balls in the picture. 

The purpose of these two items was not to deceive you. We know from past research that the perception of persons who are highly skilled in controlling their  subjective experience will sometimes be altered to coincide with that which was proposed. Our intention with respect to these items was to assess your ability to create perceptual alterations.

Press > to continue."""
display_instructions(win, debrief)

# ------------------------------------------------------------------------------------------------------ # 
# Calculate the subjective score 
def calculate_subjective_score(responses):
    # Helper function to convert to float and handle non-numeric values
    def to_float(value):
        try:
            return float(value)
        except (ValueError, TypeError):
            return None

    # Item 4: Calculate the mean for Sweet and Sour Taste
    taste_responses = [to_float(responses.get("Sweet_Taste_Subjective")), to_float(responses.get("Sour_Taste_Subjective"))]
    valid_taste_responses = [r for r in taste_responses if r is not None]
    taste_mean = np.mean(valid_taste_responses) if valid_taste_responses else None

    # Item 10: Calculate the geometric mean for Urge and Memory of Posthypnotic suggestion
    urge = to_float(responses.get("Post_Session_Urge_Subjective"))
    memory = to_float(responses.get("Post_Session_Memory_Subjective"))
    post_session_geom_mean = np.sqrt(urge * memory) if urge is not None and memory is not None else None
    
    # List of all subjective responses
    subjective_responses = [
        to_float(responses.get("Hand_Lowering_Subjective")),
        to_float(responses.get("Moving_Hands_Subjective")),
        to_float(responses.get("Mosquito_Subjective")),
        taste_mean,  # Use the mean of sweet and sour tastes
        to_float(responses.get("Arm_Rigidity_Subjective")),
        to_float(responses.get("Arm_Immobilization_Subjective")),
        to_float(responses.get("Music_Hallucination_Subjective")),
        to_float(responses.get("Negative_Visual_Hallucination_Subjective")),
        to_float(responses.get("Amnesia_Subjective")),
        post_session_geom_mean  # Use the geometric mean of urge and memory
    ]

    # Remove None values from the list for mean calculation
    valid_responses = [r for r in subjective_responses if r is not None]
    
    # Calculate overall mean subjective score
    overall_mean_subjective_score = np.mean(valid_responses) if valid_responses else None
    
    # Return all relevant values (individual means and overall score)
    return {
        "Taste_Mean": taste_mean,
        "Post_Session_Geom_Mean": post_session_geom_mean,
        "Subjective_Score": overall_mean_subjective_score
    }

scores = calculate_subjective_score({
    'Hand_Lowering_Subjective': q1_subj_response,
    'Moving_Hands_Subjective': q2_subj_response,
    'Mosquito_Subjective': q3_subj_response,
    'Sweet_Taste_Subjective': q4A_subj_response,
    'Sour_Taste_Subjective': q4B_subj_response,
    'Arm_Rigidity_Subjective': q5_subj_response,
    'Arm_Immobilization_Subjective': q6_subj_response,  
    'Music_Hallucination_Subjective': q7_subj_response,
    'Negative_Visual_Hallucination_Subjective': q8_subj_response,
    'Amnesia_Subjective': q9_subj_response,
    'Post_Session_Urge_Subjective': q10A_subj_response,
    'Post_Session_Memory_Subjective': q10B_subj_response
})
print(scores)

taste_mean, post_session_geom_mean, overall_subjective_score = (
    scores["Taste_Mean"], scores["Post_Session_Geom_Mean"], scores["Subjective_Score"])

# ------------------------------------------------------------------------------------------------------ # 
# Save participant's responses in a CSV file
data = pd.DataFrame({
    'Participant_ID': [participant_info['Participant ID']],
    'Age': [participant_info['Age']],
    'Gender': [participant_info['Gender']],
    'Handedness': [participant_info['Handedness']],
    'English Proficiency': [participant_info['English Proficiency']],
    'Native language': [participant_info['Native Language']],
    'Depth_of_Experience': [q0_response],
    'Hand_Lowering_Subjective': [q1_subj_response],
    'Moving_Hands_Subjective': [q2_subj_response],
    'Mosquito_Subjective': [q3_subj_response],
    'Sweet_Taste_Subjective': [q4A_subj_response],
    'Sour_Taste_Subjective': [q4B_subj_response],
    "Taste_Mean": [taste_mean],
    'Arm_Rigidity_Subjective': [q6_subj_response],
    'Arm_Immobilization_Subjective': [q6_subj_response],
    'Music_Hallucination_Subjective': [q7_subj_response],
    'Negative_Visual_Hallucination_Subjective': [q8_subj_response],
    'Amnesia_Objective_1': [text1_response_text],
    'Amnesia_Objective_2': [text2_response_text],
    'Amnesia_Subjective': [q9_subj_response],
    'Post_Session_Objective': [space_bar_press_count],
    'Post_Session_Urge_Subjective': [q10A_subj_response],
    'Post_Session_Memory_Subjective': [q10B_subj_response],
    "Post_Session_Geom_Mean": [post_session_geom_mean],
    'Subjective_Score': [overall_subjective_score]
})

data.to_csv(filename, index=False)

# Final completion message
final_completion_text = """
Thank you for completing the first questionnaire. 

Please inform the experimenter that you are ready to begin the next and final part.
"""
# Display the final completion message
display_instructions(win, final_completion_text)

# ------------------------------------------------------------------------------------------------------ # 
# Close the window
win.close()

# ------------------------------------------------------------------------------------------------------ # 
# ------------------------------------------------------------------------------------------------------ # 
# ------------------------------------------------------------------------------------------------------ # 