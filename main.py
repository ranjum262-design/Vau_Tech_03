import processor 
def main():
    raw_data =[ 10.32,76,89,56,90,43]
    print("--Data ProcessingTask--")
    avg=processor.calculate_average(raw_data)
    print(f"-- Average numbers: {avg}")
    limit=50
    high_values=processor.filter_high_values(raw_data,limit)
    print(f"-- High Values above {limit}: {high_values}")
    stats = processor.get_summary_data(raw_data)
    print(f"Full Summary: {stats}")
if __name__ == "__main__":
 main()
    