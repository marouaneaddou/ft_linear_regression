
import csv 

def read_dataset() -> list[dict[str,int]]:
    dataset = []
    with open("data.csv", "r") as f:
        data = csv.DictReader(f)
        for row in data:
            dataset.append( {
                'km' : int( row['km']),
                'price' : int( row['price']),
            } )
    return dataset