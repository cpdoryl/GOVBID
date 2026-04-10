import React from 'react';
import { useParams } from 'react-router-dom';

function BidDetailPage() {
  const { id } = useParams();
  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Bid Detail - {id}</h1>
      <p className="text-gray-600">Bid detail page coming soon...</p>
    </div>
  );
}

export default BidDetailPage;
