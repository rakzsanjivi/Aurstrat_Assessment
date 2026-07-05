import os
import re
from fpdf import FPDF
from fpdf.enums import XPos, YPos

class AurstratADRReport(FPDF):
    def __init__(self):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.set_margins(20, 20, 20)
        self.set_auto_page_break(auto=True, margin=20)
        
    def clean_text(self, text):
        if not text:
            return ""
        # Replace common unicode characters with latin-1 safe ones
        text = text.replace("—", " - ")
        text = text.replace("–", " - ")
        text = text.replace("“", '"')
        text = text.replace("”", '"')
        text = text.replace("‘", "'")
        text = text.replace("’", "'")
        text = text.replace("\u2014", " - ")
        text = text.replace("\u2013", " - ")
        text = text.replace("\u201c", '"')
        text = text.replace("\u201d", '"')
        text = text.replace("\u2018", "'")
        text = text.replace("\u2019", "'")
        text = text.replace("\u2022", "*")
        # Replace box drawing characters
        text = text.replace("│", "|")
        text = text.replace("─", "-")
        text = text.replace("┌", "+")
        text = text.replace("┐", "+")
        text = text.replace("└", "+")
        text = text.replace("┘", "+")
        text = text.replace("├", "+")
        text = text.replace("┤", "+")
        text = text.replace("┬", "+")
        text = text.replace("┴", "+")
        text = text.replace("┼", "+")
        return text

    def header(self):
        if self.page_no() > 1:
            self.set_font("helvetica", "I", 8)
            self.set_text_color(100, 116, 139)  # Slate-500
            
            # Left aligned title
            title_text = self.clean_text("Aurstrat Technology — AI Mentor Architecture & Assessment")
            self.cell(0, 10, title_text, border=0, align="L", new_x=XPos.RIGHT, new_y=YPos.TOP)
            
            # Right aligned CONFIDENTIAL (moving back to page margin and drawing line)
            self.set_x(-40)
            self.cell(20, 10, "CONFIDENTIAL", border=0, align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            
            self.set_draw_color(226, 232, 240)  # Slate-200
            self.set_line_width(0.2)
            self.line(20, 28, 190, 28)
            self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(148, 163, 184)  # Slate-400
        # Page Number
        self.cell(0, 10, f"Page {self.page_no()}", border=0, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def create_cover_page(self):
        self.add_page()
        # Header spacing
        self.ln(30)
        
        # Company Logo/Branding
        self.set_font("helvetica", "B", 12)
        self.set_text_color(15, 118, 110)  # Teal-700
        self.cell(0, 10, "AURSTRAT TECHNOLOGY", border=0, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(5)
        
        # Large Title
        self.set_font("helvetica", "B", 26)
        self.set_text_color(30, 41, 59)  # Slate-800
        title_text = self.clean_text("AI Mentor Feature\nArchitecture Decision Report & Assessment")
        self.multi_cell(0, 15, title_text)
        self.ln(10)
        
        # Subtitle
        self.set_font("helvetica", "", 12)
        self.set_text_color(100, 116, 139)  # Slate-500
        subtitle_text = self.clean_text(
            "Evaluation of LLM implementation strategies, prototype performance, "
            "and risk analysis for early-stage startup feedback."
        )
        self.multi_cell(0, 8, subtitle_text)
        self.ln(35)
        
        # Metadata Block
        self.set_draw_color(15, 118, 110)
        self.set_line_width(1)
        self.line(20, self.get_y(), 60, self.get_y())
        self.ln(5)
        
        metadata = [
            ("Role:", "AI/ML Engineering Intern"),
            ("Status:", "Approved / Reference Design"),
            ("Date:", "July 5, 2026"),
            ("Target:", "Engineering & Product Leadership"),
            ("Prototype:", "Google Gemini API (gemini-2.5-flash)"),
        ]
        
        for label, val in metadata:
            self.set_font("helvetica", "B", 10)
            self.set_text_color(71, 85, 105)  # Slate-600
            self.cell(30, 6, label, border=0, new_x=XPos.RIGHT, new_y=YPos.TOP)
            self.set_font("helvetica", "", 10)
            self.set_text_color(51, 65, 85)
            self.cell(0, 6, self.clean_text(val), border=0, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            
        self.ln(20)

    def write_markdown_content(self, file_path):
        if not os.path.exists(file_path):
            print(f"Error: {file_path} not found.")
            return

        print(f"Parsing {file_path}...")
        self.add_page()
        
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        in_table = False
        table_headers = []
        table_rows = []

        for line in lines:
            line_str = line.strip()
            
            # Skip empty lines if not in table, but keep paragraph breaks
            if not line_str:
                if in_table:
                    # End of table, render it
                    self.render_table(table_headers, table_rows)
                    in_table = False
                    table_headers = []
                    table_rows = []
                else:
                    self.ln(4)
                continue
            
            # Handle headers
            if line_str.startswith("# "):
                # Document Title (Level 1)
                self.ln(6)
                self.set_font("helvetica", "B", 18)
                self.set_text_color(15, 118, 110)  # Teal
                title_text = self.clean_text(line_str[2:].replace("**", "").replace("*", ""))
                self.cell(0, 12, title_text, border=0, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
                self.set_draw_color(15, 118, 110)
                self.set_line_width(0.5)
                self.line(20, self.get_y(), 190, self.get_y())
                self.ln(6)
                continue
                
            elif line_str.startswith("## "):
                # Heading 2
                self.ln(4)
                self.set_font("helvetica", "B", 13)
                self.set_text_color(30, 41, 59)  # Slate-800
                heading_text = self.clean_text(line_str[3:].replace("**", "").replace("*", ""))
                self.cell(0, 10, heading_text, border=0, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
                self.ln(2)
                continue
                
            elif line_str.startswith("### "):
                # Heading 3
                self.ln(3)
                self.set_font("helvetica", "B", 10.5)
                self.set_text_color(71, 85, 105)  # Slate-600
                subheading_text = self.clean_text(line_str[4:].replace("**", "").replace("*", ""))
                self.cell(0, 8, subheading_text, border=0, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
                self.ln(1)
                continue

            # Handle horizontal separators
            if line_str == "---":
                self.ln(3)
                self.set_draw_color(226, 232, 240)
                self.set_line_width(0.2)
                self.line(20, self.get_y(), 190, self.get_y())
                self.ln(3)
                continue

            # Handle tables
            if line_str.startswith("|"):
                # Table Row
                parts = [p.strip() for p in line_str.split("|")[1:-1]]
                if all(re.match(r"^:?-+:?$", p) for p in parts):
                    # Separator row, skip it
                    continue
                
                # Clean parts
                parts = [self.clean_text(p) for p in parts]
                
                if not in_table:
                    in_table = True
                    table_headers = parts
                else:
                    table_rows.append(parts)
                continue
            elif in_table:
                # If we were in a table but this line doesn't start with |, render table
                self.render_table(table_headers, table_rows)
                in_table = False
                table_headers = []
                table_rows = []

            # Handle bullet lists
            if line_str.startswith("* ") or line_str.startswith("- "):
                clean_text = line_str[2:]
                clean_text = self.clean_text(self.format_inline_markdown(clean_text))
                
                self.set_x(25)
                self.set_font("helvetica", "", 9.5)
                self.set_text_color(51, 65, 85)
                
                # Standard hyphen bullet point (safe for core fonts)
                self.cell(5, 6, "-", border=0, new_x=XPos.RIGHT, new_y=YPos.TOP, align="L") 
                self.multi_cell(0, 6, clean_text)
                self.ln(1)
                continue
            
            # Handle standard paragraphs
            if not in_table:
                clean_text = self.clean_text(self.format_inline_markdown(line_str))
                self.set_font("helvetica", "", 9.5)
                self.set_text_color(51, 65, 85)
                self.multi_cell(0, 5.5, clean_text)
                self.ln(1.5)
                
        # Final cleanup for table if it ended at the EOF
        if in_table:
            self.render_table(table_headers, table_rows)

    def format_inline_markdown(self, text):
        text = text.replace("**", "")
        text = text.replace("`", "")
        text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)
        return text

    def render_table(self, headers, rows):
        self.ln(4)
        col_count = len(headers)
        if col_count == 0:
            return
            
        page_width = 170  # A4 width minus margins
        
        # Specially balance the comparison matrix table
        if col_count == 4:
            widths = [45, 41, 41, 43]
        else:
            widths = [page_width / col_count] * col_count

        # Render Header
        self.set_font("helvetica", "B", 8.5)
        self.set_fill_color(241, 245, 249)  # Slate-100 background
        self.set_text_color(30, 41, 59)
        self.set_draw_color(203, 213, 225)  # Slate-300
        
        for i, header in enumerate(headers):
            self.cell(widths[i], 8, self.clean_text(header), border=1, align="C", fill=True, 
                      new_x=XPos.RIGHT if i < col_count - 1 else XPos.LMARGIN,
                      new_y=YPos.TOP if i < col_count - 1 else YPos.NEXT)

        # Render Rows
        self.set_font("helvetica", "", 8)
        self.set_text_color(51, 65, 85)
        
        for r_idx, row in enumerate(rows):
            # Calculate row height
            max_lines = 1
            for i, val in enumerate(row):
                char_limit = int(widths[i] * 1.5)
                lines = (len(val) // char_limit) + 1
                if lines > max_lines:
                    max_lines = lines
            
            h = max_lines * 5.5
            
            # Check page break
            x = self.get_x()
            y = self.get_y()
            if y + h > 265:
                self.add_page()
                y = self.get_y()
                # Redraw headers
                self.set_font("helvetica", "B", 8.5)
                self.set_fill_color(241, 245, 249)
                for i, header in enumerate(headers):
                    self.cell(widths[i], 8, self.clean_text(header), border=1, align="C", fill=True,
                              new_x=XPos.RIGHT if i < col_count - 1 else XPos.LMARGIN,
                              new_y=YPos.TOP if i < col_count - 1 else YPos.NEXT)
                y = self.get_y()
            
            for i, val in enumerate(row):
                self.set_xy(x, y)
                if col_count == 4 and i == 3:
                    self.set_fill_color(240, 253, 250)  # Very light teal/green
                    self.set_font("helvetica", "B", 7.5)
                else:
                    self.set_fill_color(255, 255, 255)
                    self.set_font("helvetica", "", 8)
                    
                self.multi_cell(widths[i], 4.5, self.clean_text(val), border=1, fill=True)
                x += widths[i]
                
            self.set_xy(20, y + h)
            
        self.ln(4)

def compile_pdf():
    pdf = AurstratADRReport()
    pdf.create_cover_page()
    
    # Write components
    pdf.write_markdown_content("Architecture_Decision_Report.md")
    pdf.write_markdown_content("Failure_Analysis.md")
    pdf.write_markdown_content("AI_Usage_Declaration.md")
    
    output_filename = "Architecture_Decision_Report.pdf"
    pdf.output(output_filename)
    print(f"\nSuccessfully generated {output_filename}!")

if __name__ == "__main__":
    compile_pdf()
