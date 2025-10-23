#  Unique URL Parameter Filter

This Python script filters URLs by keeping only those that contain **at least one unique query parameter value**. It's useful for bug bounty hunters, web researchers, or automation scripts where duplicate URL parameter values should be avoided.

---

##  Features

-  Reads URLs from a file (`links.txt`)
-  Keeps only URLs where **at least one parameter value hasn't been seen before**
-  Outputs filtered URLs to `unique_links.txt`
-  Handles multiple parameters & values per URL
-  Prevents duplicate scanning during fuzzing, crawling, or testing

---

##  Project Structure
.    
├── links.txt # Input file (list of URLs)    
├── unique_links.txt # Output file (generated)    
├── unique_url_filter.py # Script (your Python file)     


---

## 🛠 How It Works (In Simple Terms)

1. Reads all URLs from `links.txt`
2. Extracts query parameters (e.g., `?id=123&name=test`)
3. Tracks parameter **values seen before**
4. Saves only URLs with **new/unseen** parameter values
5. Writes them into `unique_links.txt`

---

##  Usage

### 1. Add URLs to `links.txt`

https://example.com/page?id=1    
https://example.com/page?id=1    
https://example.com/page?id=2&name=admin    
https://example.com/page?id=2&name=admin    
https://example.com/page?id=3    

### 2. Run the script

```python3 unique_url_filter.py```

### 3. Output (unique_links.txt) will look like:
```
https://example.com/page?id=1
https://example.com/page?id=2&name=admin
https://example.com/page?id=3
```

## Requirements

- Python 3.x
- A file named ```links.txt``` in the same directory

---
