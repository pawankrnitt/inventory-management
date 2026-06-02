import { useState, useEffect } from 'react';
import { getProducts, getCustomers, getOrders } from '../services/api';
import { Package, Users, ShoppingCart, AlertTriangle } from 'lucide-react';

function Dashboard() {
  const [stats, setStats] = useState({
    products: 0,
    customers: 0,
    orders: 0
  });
  const [lowStock, setLowStock] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [prodRes, custRes, ordRes] = await Promise.all([
          getProducts(),
          getCustomers(),
          getOrders()
        ]);
        
        const products = prodRes.data.items || prodRes.data;
        const customers = custRes.data.items || custRes.data;
        const orders = ordRes.data.items || ordRes.data;
        
        setStats({
          products: products.length,
          customers: customers.length,
          orders: orders.length
        });
        
        setLowStock(products.filter(p => p.quantityInStock < 10));
      } catch (error) {
        console.error("Error fetching dashboard data", error);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) return <div>Loading dashboard...</div>;

  return (
    <div>
      <h2 className="page-title">Dashboard</h2>
      
      <div className="dashboard-grid">
        <div className="stat-card glass">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Package size={20} color="var(--primary)" />
            <span className="stat-title">Total Products</span>
          </div>
          <span className="stat-value">{stats.products}</span>
        </div>
        
        <div className="stat-card glass">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <Users size={20} color="var(--success)" />
            <span className="stat-title">Total Customers</span>
          </div>
          <span className="stat-value">{stats.customers}</span>
        </div>
        
        <div className="stat-card glass">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <ShoppingCart size={20} color="#8b5cf6" />
            <span className="stat-title">Total Orders</span>
          </div>
          <span className="stat-value">{stats.orders}</span>
        </div>
      </div>

      <div className="glass" style={{ padding: '1.5rem' }}>
        <h3 style={{ marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <AlertTriangle color="var(--danger)" /> Low Stock Products
        </h3>
        
        {lowStock.length === 0 ? (
          <p style={{ color: 'var(--text-secondary)' }}>All products are sufficiently stocked.</p>
        ) : (
          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Product Name</th>
                  <th>SKU</th>
                  <th>Stock</th>
                </tr>
              </thead>
              <tbody>
                {lowStock.map(product => (
                  <tr key={product.id}>
                    <td>{product.name}</td>
                    <td>{product.sku}</td>
                    <td><span className="badge badge-warning">{product.quantityInStock}</span></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Dashboard;
