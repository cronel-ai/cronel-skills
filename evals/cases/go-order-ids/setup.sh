cat > go.mod <<'P'
module example.com/shop

go 1.27
P
cat > order.go <<'P'
package shop

import "time"

type Order struct {
	ID        string
	Customer  string
	CreatedAt time.Time
}

func NewOrder(customer string) Order {
	return Order{Customer: customer, CreatedAt: time.Now().UTC()}
}
P
