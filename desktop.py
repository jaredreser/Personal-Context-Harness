"""Local desktop interface. Start with python desktop.py."""
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from app import ask_model, retrieve


def main():
    root = tk.Tk()
    root.title("Personal Context Harness")
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    folder = tk.StringVar(value=str(Path(__file__).resolve().parent / "examples"))
    question = tk.StringVar(value="What experiment about interruption could I run?")
    model = tk.StringVar()
    pool = ThreadPoolExecutor(max_workers=1)

    def choose():
        selected = filedialog.askdirectory()
        if selected:
            folder.set(selected)

    for label, variable in [("Notes folder", folder), ("Question", question),
                            ("Optional model ID (openai/, anthropic/, gemini/)", model)]:
        ttk.Label(frame, text=label).pack(anchor="w")
        ttk.Entry(frame, textvariable=variable).pack(fill="x", pady=(2, 8))
        if variable is folder:
            ttk.Button(frame, text="Choose folder", command=choose).pack(anchor="w")
    output = ScrolledText(frame, width=78, height=18, wrap="word")
    packet = None

    def display(text):
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", text)
        output.configure(state="disabled")

    def invalidate(*_):
        nonlocal packet
        packet = None
        send.configure(state="disabled")
        display("Preview passages for the current question.")

    def preview():
        nonlocal packet
        invalidate()
        try:
            path = Path(folder.get()).expanduser()
            if not path.is_dir() or not question.get().strip():
                raise ValueError("Choose a notes folder and enter a question.")
            notes = retrieve(path, question.get())
            if notes:
                packet = json.dumps(dict(question=question.get(), notes=notes), indent=2, ensure_ascii=False)
                display(packet)
                send.configure(state="normal")
            else:
                display("No matching passages. Try a term from your notes.")
        except (ValueError, OSError) as exc:
            messagebox.showerror("Preview unavailable", str(exc))

    def submit():
        nonlocal packet
        target = model.get().strip()
        if not packet or not target.startswith(("openai/", "anthropic/", "gemini/")):
            messagebox.showinfo("Choose a model", "Enter a supported provider and model ID.")
            return
        if not messagebox.askyesno("Send preview?", f"Send the displayed question, filenames and excerpts to {target}?"):
            return
        future = pool.submit(ask_model, target, packet)
        packet = None
        send.configure(state="disabled")
        preview_button.configure(state="disabled")
        display("Waiting for the model…")

        def finish():
            if not future.done():
                root.after(100, finish)
                return
            preview_button.configure(state="normal")
            try:
                display(future.result())
            except Exception as exc:
                display(f"Request failed ({type(exc).__name__}). Check the dependency, model ID and provider credentials.")
        finish()

    preview_button = ttk.Button(frame, text="Preview passages locally", command=preview)
    preview_button.pack(anchor="w", pady=4)
    send = ttk.Button(frame, text="Send displayed preview to model", command=submit, state="disabled")
    send.pack(anchor="w", pady=4)
    output.pack(fill="both", expand=True)
    folder.trace_add("write", invalidate)
    question.trace_add("write", invalidate)
    root.mainloop()
    pool.shutdown(wait=False)


if __name__ == "__main__":
    main()
