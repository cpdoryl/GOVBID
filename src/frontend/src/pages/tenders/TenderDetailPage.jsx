import React from 'react';
import { useParams } from 'react-router-dom';

function TenderDetailPage() {
  const { id } = useParams();
  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Tender Detail - {id}</h1>
      <p className="text-gray-600">Tender detail page coming soon...</p>
    </div>
  );
}

export default TenderDetailPage;
