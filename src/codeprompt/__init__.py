import os
import glob
import argparse
import fnmatch
import subprocess
from pathlib import Path


def copy_to_clipboard(text):
    """
    Copy text to macOS clipboard using pbcopy
    """
    process = subprocess.Popen('pbcopy', env={'LANG': 'en_US.UTF-8'}, stdin=subprocess.PIPE)
    process.communicate(text.encode('utf-8'))


def should_ignore(file_path, ignore_patterns):
    """
    Check if a file should be ignored based on provided patterns
    """
    if not ignore_patterns:
        return False
    
    for pattern in ignore_patterns:
        if fnmatch.fnmatch(file_path, pattern):
            return True
    return False


def create_prompt(patterns, ignore_patterns=None, max_size_mb=None, start_marker="```", end_marker="```"):
    """
    Create a prompt from files matching the specified patterns
    """
    all_files = []
    result = []
    max_size = None
    
    if max_size_mb:
        max_size = max_size_mb * 1024 * 1024  # Convert MB to bytes
    
    # Collect all files matching the patterns
    for pattern in patterns:
        # Normalize pattern paths
        pattern = os.path.normpath(pattern)
        matched_files = glob.glob(pattern, recursive=True)
        print(f"Pattern '{pattern}' matched {len(matched_files)} file(s)")
        all_files.extend(matched_files)
    
    # Remove duplicates and sort for consistent output
    all_files = sorted(set(all_files))
    print(f"Found {len(all_files)} unique file(s) to process")
    
    total_size = 0
    included_count = 0
    
    for file_path in all_files:
        if os.path.isdir(file_path):
            print(f"Skipping directory: {file_path}")
            continue
            
        if should_ignore(file_path, ignore_patterns):
            print(f"Ignoring file: {file_path}")
            continue
        
        if max_size:
            file_size = os.path.getsize(file_path)
            if total_size + file_size > max_size:
                print(f"Warning: Max size limit reached ({max_size_mb}MB). Some files omitted.")
                break
            total_size += file_size
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
                file_ext = Path(file_path).suffix.lstrip('.')
                language_marker = file_ext if file_ext else "text"
                
                result.append(f"File: {file_path}\n{start_marker}{language_marker}")
                result.append(content)
                result.append(f"{end_marker}\n")
                
                included_count += 1
                print(f"Including file ({included_count}): {file_path}")
        except UnicodeDecodeError:
            print(f"Warning: Could not read {file_path} as text. Skipping.")
        except Exception as e:
            print(f"Error reading {file_path}: {str(e)}. Skipping.")
    
    return "\n".join(result)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a combined prompt from files for LLMs")
    parser.add_argument("patterns", nargs="+", help="Glob patterns to match files (e.g., 'src/**/*.py')")
    parser.add_argument("-i", "--ignore", nargs="+", help="Patterns to ignore (e.g., '*.pyc', '*/venv/*')")
    parser.add_argument("-c", "--clipboard", action="store_true", help="Copy the result to clipboard")
    parser.add_argument("-o", "--output", help="Write the result to a file")
    parser.add_argument("-m", "--max-size", type=float, help="Maximum size in MB for the combined output")
    parser.add_argument("--start-marker", default="```", help="Custom start marker (default: ```)")
    parser.add_argument("--end-marker", default="```", help="Custom end marker (default: ```)")
    
    args = parser.parse_args()
    
    print(f"Processing glob patterns: {', '.join(args.patterns)}")
    if args.ignore:
        print(f"Using ignore patterns: {', '.join(args.ignore)}")
    
    prompt = create_prompt(
        args.patterns, 
        args.ignore, 
        args.max_size,
        args.start_marker,
        args.end_marker
    )
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(prompt)
        print(f"Prompt written to {args.output}")
    
    if args.clipboard:
        copy_to_clipboard(prompt)
        print("Prompt copied to clipboard")
    
    if not args.output and not args.clipboard:
        print(prompt)
