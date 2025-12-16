import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from data_manager import load_students, save_students

class TrackEdApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TrackEd")
        self.root.geometry("1366x768")
        self.root.configure(bg="#E5A647")
        
        # Data storage
        self.students = load_students()
        self.current_barangay = ""
        self.selected_student_id = None
        
        # Color scheme
        self.colors = {
            'bg': '#E5A647',
            'dark_brown': '#6B3431',
            'light_yellow': '#F4C96B',
            'button_brown': '#5C2827'
        }
        
        # Show landing page
        self.show_landing_page()
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_landing_page(self):
        self.clear_window()
        
        # Main container
        container = tk.Frame(self.root, bg=self.colors['bg'])
        container.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title
        title_label = tk.Label(
            container,
            text="TrackEd",
            font=("Arial", 72, "bold"),
            bg=self.colors['bg'],
            fg=self.colors['dark_brown']
        )
        title_label.pack(pady=(0, 10))
        
        # Subtitle
        subtitle_label = tk.Label(
            container,
            text="Educational Assistance Grantee Tracker",
            font=("Arial", 24),
            bg=self.colors['bg'],
            fg=self.colors['dark_brown']
        )
        subtitle_label.pack(pady=(0, 60))
        
        # Barangay input
        self.barangay_entry = tk.Entry(
            container,
            font=("Arial", 18),
            width=25,
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            relief='solid',
            bd=2
        )
        self.barangay_entry.insert(0, "Enter your Barangay")
        self.barangay_entry.bind('<FocusIn>', lambda e: self.on_entry_focus(self.barangay_entry, "Enter your Barangay"))
        self.barangay_entry.bind('<FocusOut>', lambda e: self.on_entry_unfocus(self.barangay_entry, "Enter your Barangay"))
        self.barangay_entry.pack(pady=20)
        
        # Enter button
        enter_btn = tk.Button(
            container,
            text="Enter Button",
            font=("Arial", 20, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            relief='raised',
            bd=0,
            command=self.enter_barangay
        )
        enter_btn.pack(pady=20)
        
        # Data status label
        if self.students:
            data_status = tk.Label(
                container,
                text=f"✓ Data loaded: {len(self.students)} students",
                font=("Arial", 10),
                bg=self.colors['bg'],
                fg="green"
            )
            data_status.pack(pady=10)
    
    def on_entry_focus(self, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
    
    def on_entry_unfocus(self, entry, placeholder):
        if entry.get() == "":
            entry.insert(0, placeholder)
    
    def enter_barangay(self):
        barangay = self.barangay_entry.get()
        if barangay and barangay != "Enter your Barangay":
            self.current_barangay = barangay
            self.show_home_page()
        else:
            messagebox.showwarning("Warning", "Please enter a barangay name")
    
    def show_home_page(self):
        self.clear_window()
        
        # Create main frame with border
        main_frame = tk.Frame(self.root, bg=self.colors['dark_brown'], padx=30, pady=30)
        main_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Navigation frame
        nav_frame = tk.Frame(main_frame, bg=self.colors['dark_brown'])
        nav_frame.pack(fill='x', pady=(0, 20))
        
        # Navigation buttons
        home_btn = tk.Button(
            nav_frame,
            text="Home",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=15,
            height=2,
            relief='flat',
            command=self.show_home_page
        )
        home_btn.pack(side='left', padx=2)
        
        reg_btn = tk.Button(
            nav_frame,
            text="Student Registration",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat',
            command=self.show_registration_page
        )
        reg_btn.pack(side='left', padx=2)
        
        scholars_btn = tk.Button(
            nav_frame,
            text="Scholars Record",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat',
            command=self.show_scholars_record
        )
        scholars_btn.pack(side='left', padx=2)
        
        # Data status indicator
        if self.students:
            data_label = tk.Label(
                nav_frame,
                text=f"Total Students: {len(self.students)}",
                font=("Arial", 12),
                bg=self.colors['dark_brown'],
                fg=self.colors['light_yellow']
            )
            data_label.pack(side='right', padx=20)
        
        # Content frame
        content_frame = tk.Frame(main_frame, bg=self.colors['light_yellow'])
        content_frame.pack(fill='both', expand=True)
        
        # Title
        title = tk.Label(
            content_frame,
            text=f"BARANGAY {self.current_barangay.upper()}!",
            font=("Arial", 48, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown']
        )
        title.pack(pady=40)
        
        # Cards container
        cards_frame = tk.Frame(content_frame, bg=self.colors['light_yellow'])
        cards_frame.pack(expand=True)
        
        # Student Registration Card
        reg_card = tk.Frame(cards_frame, bg=self.colors['light_yellow'])
        reg_card.pack(side='left', padx=40)
        
        reg_card_btn = tk.Button(
            reg_card,
            text="Student Registration",
            font=("Arial", 18, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=20,
            height=2,
            relief='raised',
            command=self.show_registration_page
        )
        reg_card_btn.pack(pady=(0, 20))
        
        reg_desc = tk.Label(
            reg_card,
            text="Student Registration serves as the official\n"
                "entry point for encoding scholar\n"
                "information into the Scholarship Grantee\n"
                "Tracker system. It allows authorized\n"
                "personnel to input and verify personal\n"
                "details, educational background, and\n"
                "required documents. This process ensures\n"
                "that each student is accurately profiled,\n"
                "properly validated, and eligible for program\n"
                "monitoring and assistance.",
            font=("Arial", 12),
            bg='#DBA857',
            fg=self.colors['dark_brown'],
            justify='center',
            padx=20,
            pady=20
        )
        reg_desc.pack()
        
        # Scholars Record Card
        scholars_card = tk.Frame(cards_frame, bg=self.colors['light_yellow'])
        scholars_card.pack(side='left', padx=40)
        
        scholars_card_btn = tk.Button(
            scholars_card,
            text="Scholars Record",
            font=("Arial", 18, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=20,
            height=2,
            relief='raised',
            command=self.show_scholars_record
        )
        scholars_card_btn.pack(pady=(0, 20))
        
        scholars_desc = tk.Label(
            scholars_card,
            text="Scholars Record serves as the central\n"
                "database of all encoded scholarship\n"
                "grantees. It allows authorized personnel to\n"
                "view, edit, and maintain accurate student\n"
                "information, including personal data,\n"
                "academic background, program\n"
                "classification, and document compliance.\n"
                "This ensures transparent and efficient\n"
                "monitoring of each scholar's status within\n"
                "the barangay.",
            font=("Arial", 12),
            bg='#DBA857',
            fg=self.colors['dark_brown'],
            justify='center',
            padx=20,
            pady=20
        )
        scholars_desc.pack()
    
    def show_registration_page(self, editing=False, student_data=None):
        self.clear_window()
        
        # Create main frame with border
        main_frame = tk.Frame(self.root, bg=self.colors['dark_brown'], padx=30, pady=30)
        main_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Navigation frame
        nav_frame = tk.Frame(main_frame, bg=self.colors['dark_brown'])
        nav_frame.pack(fill='x', pady=(0, 20))
        
        # Navigation buttons
        home_btn = tk.Button(
            nav_frame,
            text="Home",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=15,
            height=2,
            relief='flat',
            command=self.show_home_page
        )
        home_btn.pack(side='left', padx=2)
        
        reg_btn = tk.Button(
            nav_frame,
            text="Student Registration",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat'
        )
        reg_btn.pack(side='left', padx=2)
        
        scholars_btn = tk.Button(
            nav_frame,
            text="Scholars Record",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat',
            command=self.show_scholars_record
        )
        scholars_btn.pack(side='left', padx=2)
        
        # Content frame
        content_frame = tk.Frame(main_frame, bg=self.colors['light_yellow'])
        content_frame.pack(fill='both', expand=True)
        
        # Create two columns
        left_frame = tk.Frame(content_frame, bg=self.colors['light_yellow'])
        left_frame.pack(side='left', fill='both', expand=True, padx=40, pady=40)
        
        right_frame = tk.Frame(content_frame, bg=self.colors['light_yellow'])
        right_frame.pack(side='right', fill='both', expand=True, padx=40, pady=40)
        
        # Left column - Student Information
        info_title = tk.Label(
            left_frame,
            text="Edit Student's Information" if editing else "Student's Information",
            font=("Arial", 24, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown']
        )
        info_title.pack(anchor='w', pady=(0, 30))
        
        # Form fields
        self.form_fields = {}
        fields = [
            "Name",
            "Age",
            "School/University",
            "Grade/Year Level",
            "Program (for college students)",
            "Father's Full Name",
            "Mother's Full Name"
        ]
        
        for field in fields:
            field_frame = tk.Frame(left_frame, bg=self.colors['light_yellow'])
            field_frame.pack(fill='x', pady=10)
            
            label = tk.Label(
                field_frame,
                text=field,
                font=("Arial", 14, "bold"),
                bg=self.colors['light_yellow'],
                fg=self.colors['dark_brown'],
                width=30,
                height=1,
                anchor='w'
            )
            label.pack(side='left')
            
            entry = tk.Entry(
                field_frame,
                font=("Arial", 14),
                bg=self.colors['button_brown'],
                fg=self.colors['light_yellow'],
                width=30,
                relief='flat'
            )
            entry.pack(side='left', padx=10)
            self.form_fields[field] = entry
            
            # Fill with existing data if editing
            if editing and student_data:
                entry.insert(0, student_data.get(field, ''))
        
        # Right column - Requirements
        req_title = tk.Label(
            right_frame,
            text="Requirements submitted:",
            font=("Arial", 24, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown']
        )
        req_title.pack(anchor='w', pady=(0, 30))
        
        # Checkboxes
        self.checkboxes = {}
        requirements = [
            "Birth Certificate",
            "Enrollment Form",
            "Photocopy of school ID (with 3 signatures)",
            "Photocopy of any valid ID (with 3 signatures)\n(for college students only)"
        ]
        
        for req in requirements:
            var = tk.BooleanVar()
            # Fill with existing data if editing
            if editing and student_data and 'requirements' in student_data:
                var.set(student_data['requirements'].get(req, False))
            cb = tk.Checkbutton(
                right_frame,
                text=req,
                variable=var,
                font=("Arial", 12),
                bg=self.colors['light_yellow'],
                fg=self.colors['dark_brown'],
                selectcolor='#F4C96B',
                activebackground=self.colors['light_yellow']
            )
            cb.pack(anchor='w', pady=10)
            self.checkboxes[req] = var
        
        # Button frame - centered at the bottom
        button_frame = tk.Frame(content_frame, bg=self.colors['light_yellow'])
        button_frame.pack(side='bottom', pady=30)
        if editing:
            # Update button for editing mode
            update_btn = tk.Button(
                button_frame,
                text="Update",
                font=("Arial", 20, "bold"),
                bg=self.colors['button_brown'],
                fg=self.colors['light_yellow'],
                width=15,
                height=1,
                relief='raised',
                command=lambda: self.update_student(student_data['id'])
            )
            update_btn.pack(side='left', padx=10)
            
            # Cancel button
            cancel_btn = tk.Button(
                button_frame,
                text="Cancel",
                font=("Arial", 20, "bold"),
                bg=self.colors['button_brown'],
                fg=self.colors['light_yellow'],
                width=15,
                height=1,
                relief='raised',
                command=self.show_scholars_record
            )
            cancel_btn.pack(side='left', padx=10)
        else:
            # Register button for new student
            register_btn = tk.Button(
                button_frame,
                text="Register",
                font=("Arial", 20, "bold"),
                bg=self.colors['button_brown'],
                fg=self.colors['light_yellow'],
                width=16,
                height=1,
                relief='raised',
                command=self.register_student
            )
            register_btn.pack()
    
    def register_student(self):
        # Validate form
        student_data = {}
        for field, entry in self.form_fields.items():
            value = entry.get().strip()
            if not value and field != "Program (for college students)":
                messagebox.showwarning("Warning", f"Please fill in {field}")
                return
            student_data[field] = value
        
        # Check requirements
        requirements_met = all(var.get() for var in self.checkboxes.values())
        student_data['status'] = 'Complete' if requirements_met else 'Incomplete'
        student_data['requirements'] = {req: var.get() for req, var in self.checkboxes.items()}
        student_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        student_data['barangay'] = self.current_barangay
        student_data['id'] = len(self.students) + 1
        
        # Add to students list
        self.students.append(student_data)
        
        # Save to JSON file
        save_students(self.students)
        
        self.show_success_modal()
    
    def update_student(self, student_id):
        """Update existing student record"""
        # Validate form
        updated_data = {}
        for field, entry in self.form_fields.items():
            value = entry.get().strip()
            if not value and field != "Program (for college students)":
                messagebox.showwarning("Warning", f"Please fill in {field}")
                return
            updated_data[field] = value
        
        # Check requirements
        requirements_met = all(var.get() for var in self.checkboxes.values())
        updated_data['status'] = 'Complete' if requirements_met else 'Incomplete'
        updated_data['requirements'] = {req: var.get() for req, var in self.checkboxes.items()}
        
        # Find and update the student
        for i, student in enumerate(self.students):
            if student['id'] == student_id:
                # Preserve original data
                updated_data['id'] = student['id']
                updated_data['barangay'] = student['barangay']
                updated_data['timestamp'] = student['timestamp']
                updated_data['last_modified'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                self.students[i] = updated_data
                break
        
        # Save to JSON file
        save_students(self.students)
        
        messagebox.showinfo("Success", "Student record updated successfully!")
        self.show_scholars_record()
    
    def delete_student(self):
        """Delete selected student record"""
        if self.selected_student_id is None:
            messagebox.showwarning("Warning", "Please select a student to delete")
            return
        
        # Confirm deletion
        result = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete student ID {self.selected_student_id}?\nThis action cannot be undone."
        )
        
        if result:
            # Find and remove the student
            self.students = [s for s in self.students if s['id'] != self.selected_student_id]
            
            # Save to JSON file
            save_students(self.students)
            
            messagebox.showinfo("Success", "Student record deleted successfully!")
            self.selected_student_id = None
            self.show_scholars_record()
    
    def edit_student(self):
        """Open edit form for selected student"""
        if self.selected_student_id is None:
            messagebox.showwarning("Warning", "Please select a student to edit")
            return
        
        # Find the student data
        student_data = None
        for student in self.students:
            if student['id'] == self.selected_student_id:
                student_data = student
                break
        
        if student_data:
            self.show_registration_page(editing=True, student_data=student_data)
        else:
            messagebox.showerror("Error", "Student record not found")
    
    def show_success_modal(self):
        # Create modal
        modal = tk.Toplevel(self.root)
        modal.title("Success")
        modal.geometry("600x300")
        modal.configure(bg=self.colors['light_yellow'])
        modal.transient(self.root)
        modal.grab_set()
        
        # Center modal
        modal.update_idletasks()
        x = (self.root.winfo_width() - 600) // 2 + self.root.winfo_x()
        y = (self.root.winfo_height() - 300) // 2 + self.root.winfo_y()
        modal.geometry(f"+{x}+{y}")
        
        # Success message
        msg = tk.Label(
            modal,
            text="Student successfully registered!",
            font=("Arial", 24, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown']
        )
        msg.pack(pady=50)
        
        # Register Another button
        another_btn = tk.Button(
            modal,
            text="Register Another",
            font=("Arial", 16, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            command=lambda: [modal.destroy(), self.clear_form()]
        )
        another_btn.pack(pady=10)
        
        # Done button
        done_btn = tk.Button(
            modal,
            text="Done",
            font=("Arial", 16, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            command=lambda: [modal.destroy(), self.show_home_page()]
        )
        done_btn.pack(pady=10)
    
    def clear_form(self):
        for entry in self.form_fields.values():
            entry.delete(0, tk.END)
        for var in self.checkboxes.values():
            var.set(False)
    
    def show_scholars_record(self):
        self.clear_window()
        self.selected_student_id = None
        
        # Create main frame with border
        main_frame = tk.Frame(self.root, bg=self.colors['dark_brown'], padx=30, pady=30)
        main_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Navigation frame
        nav_frame = tk.Frame(main_frame, bg=self.colors['dark_brown'])
        nav_frame.pack(fill='x', pady=(0, 20))
        
        # Navigation buttons
        home_btn = tk.Button(
            nav_frame,
            text="Home",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=15,
            height=2,
            relief='flat',
            command=self.show_home_page
        )
        home_btn.pack(side='left', padx=2)
        
        reg_btn = tk.Button(
            nav_frame,
            text="Student Registration",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat',
            command=self.show_registration_page
        )
        reg_btn.pack(side='left', padx=2)
        
        scholars_btn = tk.Button(
            nav_frame,
            text="Scholars Record",
            font=("Arial", 16, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown'],
            width=18,
            height=2,
            relief='flat'
        )
        scholars_btn.pack(side='left', padx=2)
        
        # Data status
        if self.students:
            data_label = tk.Label(
                nav_frame,
                text=f"Total Records: {len(self.students)} | Complete: {sum(1 for s in self.students if s.get('status') == 'Complete')}",
                font=("Arial", 12),
                bg=self.colors['dark_brown'],
                fg=self.colors['light_yellow']
            )
            data_label.pack(side='right', padx=20)
        
        # Content frame
        content_frame = tk.Frame(main_frame, bg=self.colors['light_yellow'])
        content_frame.pack(fill='both', expand=True)
        
        # Title
        title = tk.Label(
            content_frame,
            text="Scholars Record Page",
            font=("Arial", 32, "bold"),
            bg=self.colors['light_yellow'],
            fg=self.colors['dark_brown']
        )
        title.pack(pady=10, padx=10)
        
        # Table frame with Treeview
        table_container = tk.Frame(content_frame, bg='white')
        table_container.pack(fill='both', expand=True)

        if not self.students:
            # Display centered "No records" message
            no_records_label = tk.Label(
                table_container,
                text="No records found. Please register students first.",
                font=("Arial", 16),
                bg='white',
                fg='black'
            )
            no_records_label.pack(expand=True)
        else:
            # Create Treeview
            columns = ("ID", "Name", "Age", "School/University", "Grade/Year Level", "Father's Name", "Mother's Name", "Status", "Date Registered")
            self.tree = ttk.Treeview(table_container, columns=columns, show='headings', height=15)

            # Define headings
            for col in columns:
                self.tree.heading(col, text=col)
                if col == "ID":
                    self.tree.column(col, width=80, anchor='center')
                elif col == "Name":
                    self.tree.column(col, width=160, anchor='center')
                else:
                    self.tree.column(col, width=120, anchor='center')

            # Add scrollbar
            scrollbar = ttk.Scrollbar(table_container, orient="vertical", command=self.tree.yview)
            self.tree.configure(yscrollcommand=scrollbar.set)

            # Pack Treeview and scrollbar
            self.tree.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            # Bind selection event
            self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)

            # Populate Treeview
            for student in self.students:
                data = (
                    student.get('id', ''),
                    student.get('Name', ''),
                    student.get('Age', ''),
                    student.get('School/University', ''),
                    student.get('Grade/Year Level', ''),
                    student.get("Father's Full Name", ''),
                    student.get("Mother's Full Name", ''),
                    student.get('status', ''),
                    student.get('timestamp', '')
                )
                self.tree.insert('', 'end', values=data)
        
        # Buttons frame
        btn_frame = tk.Frame(content_frame, bg=self.colors['light_yellow'])
        btn_frame.pack()
        
        edit_btn = tk.Button(
            btn_frame,
            text="Edit",
            font=("Arial", 14, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            relief='raised',
            command=self.edit_student
        )
        edit_btn.pack(side='left', padx=20, pady=10)
        
        delete_btn = tk.Button(
            btn_frame,
            text="Delete",
            font=("Arial", 14, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            relief='raised',
            command=self.delete_student
        )
        delete_btn.pack(side='left', padx=20, pady=10)
        
        # Save and export button
        export_btn = tk.Button(
            btn_frame,
            text="Save & Export Data",
            font=("Arial", 14, "bold"),
            bg=self.colors['button_brown'],
            fg=self.colors['light_yellow'],
            width=15,
            height=1,
            relief='raised',
            command=self.save_and_export
        )
        export_btn.pack(side='right', padx=30, pady=10)
    
    def select_student(self, student_id):
        """Store the selected student ID"""
        self.selected_student_id = student_id

    def on_tree_select(self, event):
        """Handle Treeview selection event"""
        selected_items = self.tree.selection()
        if selected_items:
            item = selected_items[0]
            values = self.tree.item(item, 'values')
            if values and values[0] != "No records found. Please register students first.":
                self.selected_student_id = int(values[0])  # ID is the first column
            else:
                self.selected_student_id = None
        else:
            self.selected_student_id = None
    
    def save_and_export(self):
        """Save data and show confirmation"""
        try:
            save_students(self.students)
            messagebox.showinfo("Success", f"Data saved to 'data.json'")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")
