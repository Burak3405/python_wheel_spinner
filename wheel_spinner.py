import tkinter as tk
import random
import winsound

items_list = []
last_winner = "" 

def add_item(event=None):
    
    new_item = item_entry.get()
    
    if new_item != "":
        items_list.append(new_item)
        display_listbox.insert(tk.END, new_item)
        item_entry.delete(0, tk.END) 
        winsound.Beep(200, 15) 
def remove_item(event):
    
    index = display_listbox.nearest(event.y)
 
    if len(items_list) > 0 and index >= 0:
        
        display_listbox.delete(index)
        
        items_list.pop(index)

def start_spin():
    
    if len(items_list) < 2:
        result_label.config(text="please add at least 2 items", fg="red")
        return
    
    spin_button.config(state=tk.DISABLED)
    
    eliminate_button.config(state=tk.DISABLED)
    
    total_spins = random.randint(12, 16) 
    initial_delay = 25
    
    animate_spin(total_spins, initial_delay)

def animate_spin(spins_left, current_delay):
    if spins_left > 0:
        
        flash_item = random.choice(items_list)
        result_label.config(text=flash_item, fg="black", font=("Arial", 24, "bold"))
        
        winsound.Beep(50 + (spins_left * 2), 15)
        
        new_delay = current_delay + 15
        
        window.after(new_delay, animate_spin, spins_left - 1, new_delay)
    else:

        global last_winner
        winner = random.choice(items_list)
        last_winner = winner 
        
        winsound.Beep(600, 300)
        
        result_label.config(text=f"Winner: {winner}", fg="green", font=("Arial", 20, "bold"))
        
        spin_button.config(state=tk.NORMAL)
        eliminate_button.config(state=tk.NORMAL) 
        

def eliminate_winner():
    global last_winner
    
    if last_winner in items_list:
        index = items_list.index(last_winner)
        
        display_listbox.delete(index)
        
        items_list.pop(index)
        
        result_label.config(text=f"Eliminated: {last_winner}", fg="red")
        
        winsound.Beep(220, 150) # Low-pitched, sad elimination sound
        
        last_winner = ""
        
        eliminate_button.config(state=tk.DISABLED)

# --- GUI SETUP ---
window = tk.Tk()
window.title("Wheel Spinner")
window.geometry("400x500")

instruction_label = tk.Label(window, text="Enter items/numbers to add to the wheel:", font=("Arial", 10))
instruction_label.pack(pady=10)

item_entry = tk.Entry(window, font=("Arial", 12), width=25)
item_entry.pack(pady=5)
item_entry.bind('<Return>', add_item)

add_button = tk.Button(window, text="Add", command=add_item, bg="lightblue")
add_button.pack(pady=5)

display_listbox = tk.Listbox(window, width=30, height=8, font=("Arial", 12))
display_listbox.pack(pady=10)

display_listbox.bind("<Button-3>", remove_item)  # Right-click to remove item

spin_button = tk.Button(window, text="Spin Wheel", font=("Arial", 14, "bold"), bg="orange", command=start_spin)
spin_button.pack(pady=15)

result_label = tk.Label(window, text="-", font=("Arial", 16))
result_label.pack(pady=10)

eliminate_button = tk.Button(window, text="Eliminate Winner", font=("Arial", 12, "bold"), bg="salmon", state=tk.DISABLED, command=eliminate_winner)
eliminate_button.pack(pady=5)

window.mainloop()