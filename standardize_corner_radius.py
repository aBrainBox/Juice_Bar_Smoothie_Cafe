import os
import re

directory = r"d:\project 2\Juice Bar & Smoothie Cafe"
html_files = [f for f in os.listdir(directory) if f.endswith(".html")]

print(f"Standardizing remaining buttons, inputs, and elements across {len(html_files)} files...")

for filename in html_files:
    filepath = os.path.join(directory, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    original_content = content

    # Replace any button class rounded-lg or rounded-md or rounded-full (on action buttons) with rounded-xl
    # 1. Any <button ... class="... rounded-lg ...">
    content = re.sub(
        r'(<button\b[^>]*class="[^"]*?\b)rounded-(?:lg|md)\b',
        r'\1rounded-xl',
        content
    )
    # 2. Any <button ... class="... rounded-full ..."> except when it's an icon-only button like p-2, w-10 h-10, w-12 h-12, theme-toggle, close-menu
    def fix_button_rounded(match):
        full_tag = match.group(0)
        # Preserve rounded-full for small icon buttons like theme toggle, mobile menu close, social icons
        if any(k in full_tag for k in ['w-10', 'h-10', 'w-12', 'h-12', 'w-8', 'h-8', 'p-2', 'p-1', 'theme-toggle', 'close-menu', 'rtl-toggle']):
            return full_tag
        return full_tag.replace('rounded-full', 'rounded-xl')

    content = re.sub(r'<button\b[^>]*class="[^"]*?\brounded-full\b[^"]*"[^>]*>', fix_button_rounded, content)

    # 3. Any <a> tag styled as a button with rounded-lg or rounded-md -> rounded-xl
    content = re.sub(
        r'(<a\b[^>]*class="[^"]*?\b(?:px-|py-|btn|cta|bg-primary|border-2)\b[^"]*?\b)rounded-(?:lg|md)\b',
        r'\1rounded-xl',
        content
    )

    # 4. Any input/select/textarea with rounded-lg or rounded-md -> rounded-xl
    content = re.sub(
        r'(<(?:input|select|textarea)\b[^>]*class="[^"]*?\b)rounded-(?:lg|md)\b',
        r'\1rounded-xl',
        content
    )

    # 5. Footer newsletter inputs & buttons
    content = re.sub(
        r'(<form[^>]*class="[^"]*flex[^"]*"[^>]*>.*?)(rounded-lg)',
        lambda m: m.group(0).replace('rounded-lg', 'rounded-xl'),
        content,
        flags=re.DOTALL
    )

    if content != original_content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated {filename}")
    else:
        print(f"No changes needed for {filename}")

print("Refinement complete.")
