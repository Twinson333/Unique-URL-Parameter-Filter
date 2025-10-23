import urllib.parse
from collections import defaultdict

def keep_unique_parameters(urls):
    # Dictionary to track seen parameter values
    seen_params = defaultdict(set)
    unique_urls = []

    for url in urls:
        parsed = urllib.parse.urlparse(url)
        query_params = urllib.parse.parse_qs(parsed.query)

        # Check if this URL has any parameter values we haven't seen before
        has_new_param = False

        for param, values in query_params.items():
            for value in values:
                if value not in seen_params[param]:
                    has_new_param = True
                    seen_params[param].add(value)

        # Only keep the URL if it contains at least one new parameter value
        if has_new_param:
            unique_urls.append(url)

    return unique_urls

def read_urls_from_file(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file if line.strip()]

def write_urls_to_file(filename, urls):
    with open(filename, 'w') as file:
        for url in urls:
            file.write(url + '\n')

def main():
    input_file = 'links.txt'
    output_file = 'unique_links.txt'

    # Read URLs from file
    urls = read_urls_from_file(input_file)
    print(f"Read {len(urls)} URLs from {input_file}")

    # Filter to keep only URLs with unique parameter values
    unique_urls = keep_unique_parameters(urls)
    print(f"Found {len(unique_urls)} URLs with unique parameter values")

    # Write results to output file
    write_urls_to_file(output_file, unique_urls)
    print(f"Results written to {output_file}")

if __name__ == "__main__":
    main()
