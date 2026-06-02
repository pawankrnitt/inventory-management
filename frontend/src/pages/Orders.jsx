import { useState, useEffect } from 'react';
import { getOrders, getCustomers, getProducts, createOrder, deleteOrder } from '../services/api';
import { Plus, Trash2 } from 'lucide-react';

function Orders() {
  const [orders, setOrders] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [isModalOpen, setIsModalOpen] = useState(false);
  
  const [formData, setFormData] = useState({
    customerId: '',
    items: []
  });

  const [selectedProduct, setSelectedProduct] = useState('');
  const [selectedQuantity, setSelectedQuantity] = useState(1);
  const [error, setError] = useState('');

  const fetchData = async () => {
    try {
      const [ordRes, custRes, prodRes] = await Promise.all([
        getOrders(), getCustomers(), getProducts()
      ]);
      setOrders(ordRes.data.items || ordRes.data);
      setCustomers(custRes.data.items || custRes.data);
      setProducts(prodRes.data.items || prodRes.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const openModal = () => {
    setError('');
    setFormData({ customerId: '', items: [] });
    setSelectedProduct('');
    setSelectedQuantity(1);
    setIsModalOpen(true);
  };

  const closeModal = () => setIsModalOpen(false);

  const addItem = () => {
    if (!selectedProduct || selectedQuantity < 1) return;
    const prod = products.find(p => p.id === parseInt(selectedProduct));
    if (!prod) return;

    if (prod.quantityInStock < selectedQuantity) {
      setError(`Only ${prod.quantityInStock} items available for ${prod.name}`);
      return;
    }


    const existing = formData.items.find(i => i.productId === prod.id);
    if (existing) {
      setError("Product already added to order. Update logic not implemented here.");
      return;
    }

    setFormData(prev => ({
      ...prev,
      items: [...prev.items, { productId: prod.id, name: prod.name, quantity: parseInt(selectedQuantity), price: prod.price }]
    }));
    setError('');
  };

  const removeItem = (productId) => {
    setFormData(prev => ({
      ...prev,
      items: prev.items.filter(i => i.productId !== productId)
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (formData.items.length === 0) {
      setError('Please add at least one product to the order');
      return;
    }
    try {
      const payload = {
        customerId: parseInt(formData.customerId),
        items: formData.items.map(i => ({
          productId: i.productId,
          quantity: i.quantity
        }))
      };
      await createOrder(payload);
      closeModal();
      fetchData();
    } catch (err) {
      setError(err.response?.data?.detail || 'An error occurred');
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to cancel this order? Stock will be restored.')) {
      try {
        await deleteOrder(id);
        fetchData();
      } catch (err) {
        console.error(err);
      }
    }
  };

  const getCustomerName = (id) => {
    const c = customers.find(c => c.id === id);
    return c ? c.fullName : 'Unknown';
  };

  if (loading) return <div>Loading orders...</div>;

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h2 className="page-title" style={{ margin: 0 }}>Orders</h2>
        <button className="btn btn-primary" onClick={openModal}>
          <Plus size={18} /> Create Order
        </button>
      </div>

      <div className="glass table-container">
        <table>
          <thead>
            <tr>
              <th>Order ID</th>
              <th>Customer</th>
              <th>Total Amount</th>
              <th>Items</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {orders.map(order => (
              <tr key={order.id}>
                <td>#{order.id}</td>
                <td>{getCustomerName(order.customerId)}</td>
                <td>${order.totalAmount.toFixed(2)}</td>
                <td>{order.items.length} items</td>
                <td>
                  <button onClick={() => handleDelete(order.id)} style={{ color: 'var(--danger)', background: 'none' }}>
                    <Trash2 size={18} />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {isModalOpen && (
        <div className="modal-overlay">
          <div className="modal-content glass">
            <h3 style={{ marginBottom: '1.5rem', fontSize: '1.25rem', fontWeight: '600' }}>Create Order</h3>
            
            {error && <div className="message message-error">{error}</div>}

            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label className="form-label">Customer</label>
                <select required value={formData.customerId} onChange={e => setFormData({...formData, customerId: e.target.value})}>
                  <option value="">Select a customer</option>
                  {customers.map(c => (
                    <option key={c.id} value={c.id}>{c.fullName} ({c.email})</option>
                  ))}
                </select>
              </div>
              
              <div className="form-group" style={{ padding: '1rem', background: 'rgba(0,0,0,0.2)', borderRadius: '8px' }}>
                <label className="form-label">Add Products</label>
                <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem' }}>
                  <select style={{ flex: 2 }} value={selectedProduct} onChange={e => setSelectedProduct(e.target.value)}>
                    <option value="">Select a product</option>
                    {products.map(p => (
                      <option key={p.id} value={p.id}>{p.name} - ${p.price} ({p.quantityInStock} in stock)</option>
                    ))}
                  </select>
                  <input style={{ flex: 1 }} type="number" min="1" value={selectedQuantity} onChange={e => setSelectedQuantity(e.target.value)} />
                  <button type="button" className="btn btn-secondary" onClick={addItem}>Add</button>
                </div>

                {formData.items.length > 0 && (
                  <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                    {formData.items.map(item => (
                      <li key={item.productId} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem', background: 'rgba(255,255,255,0.05)', borderRadius: '4px' }}>
                        <span>{item.name} (x{item.quantity})</span>
                        <div style={{ display: 'flex', gap: '1rem' }}>
                          <span>${(item.price * item.quantity).toFixed(2)}</span>
                          <button type="button" onClick={() => removeItem(item.productId)} style={{ color: 'var(--danger)', background: 'none' }}>
                            <Trash2 size={14} />
                          </button>
                        </div>
                      </li>
                    ))}
                  </ul>
                )}
                
                <div style={{ marginTop: '1rem', textAlign: 'right', fontWeight: 'bold' }}>
                  Total: ${formData.items.reduce((acc, item) => acc + (item.price * item.quantity), 0).toFixed(2)}
                </div>
              </div>

              <div className="modal-actions">
                <button type="button" className="btn btn-secondary" onClick={closeModal}>Cancel</button>
                <button type="submit" className="btn btn-primary">Place Order</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}

export default Orders;
