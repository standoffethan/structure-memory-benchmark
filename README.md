# structure-memory-benchmark
## About this Project
### These scripts were made to benchmark runtime of construction and destruction methods of data structures (2D Lists, dictionaries, sets, lists, and tuples) in Python.
### All methods used pre-generated integer and string data from .txt files. The data used for these charts had 500,000 lines of character length 100.
## Findings 
### Construction
<div style="display: flex">
  <p>Constructing dictionaries and sets are the most time consuming, as they both require hashing. This process can be extradited by using comprehensions. Surprisingly, creating 2D Lists of size [500][100] was faster, on average, than creating a single list, of size [500_000]. Unsurpringly, tuple creation was the fastest for string data.</p>
  <img src="./img/constructors_chart.jpg">
</div>

### Destruction
<div style="display: flex">
  <p><strong>First, a warning: avoid pop(0) for large datasets, at all cost.</strong> </p> 
  <p> While not depicted here (as they wouldve taken up the whole pie chart), .pop(0) on a list was 50x slower than the rest, combined. Besides from that, obviously .pop() methods were the slowest, with the exception of an anomaly--2D Lists. Popping outer and innermost elements of 2D Lists was speedy in comparison to the other methods, notably being even faster than bulk clear methods for sets and dictionaries.</p>
  <img src="./img/deconstructors_chart.png">
</div>
 
 
