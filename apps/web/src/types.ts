export interface Vendor {
  id: string;
  businessName: string;
  ownerName: string;
  areaName: string; // e.g. "Kawangware, Nairobi"
  distanceKm: number;
  isOpen: boolean;
  rating: number;
  ratingCount: number;
  specialties: string[];
  photoEmoji: string; // lightweight stand-in for a real photo in this starter
}

export interface Product {
  id: string;
  vendorId: string;
  name: string;
  category: "vegetables" | "fruits" | "tubers" | "grains_cereals" | "herbs_spices" | "other";
  unit: "kg" | "bunch" | "piece" | "litre" | "tin";
  pricePerUnit: number;
  quantityAvailable: number;
  emoji: string;
}

export interface GroupBuy {
  id: string;
  vendorId: string;
  vendorName: string;
  productName: string;
  emoji: string;
  targetQuantity: number;
  currentQuantity: number;
  unit: string;
  normalPrice: number;
  bulkPrice: number;
  deadline: string; // ISO date
  participantCount: number;
}

export interface TickerItem {
  name: string;
  price: number;
  unit: string;
  trend: "up" | "down" | "flat";
}
