def calculate_average(numbers):
   if not numbers:
    return 0
   return sum(numbers) / len(numbers)
def filter_high_values(numbers,threshold):
  return [n for n in numbers if n >threshold ]
def get_summary_data(numbers):
   summary={
   'count': len(numbers),
   'total': sum(numbers),
   'average': calculate_average(numbers)
 }
   return summary
