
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

def cost( theta0, theta1, dataset ) -> float:
    sum_erros = 0.0
    length = len(dataset)
    for i in range( length ):
        sum_erros += (dataset[i]['price'] - (theta0 + theta1* dataset[i]['km']))** 2
    return sum_erros / (2 * length)

def main():
    dataset = read_dataset()
    print( cost(1,1,dataset) )

main()