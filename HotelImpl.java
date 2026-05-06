import java.rmi.server.UnicastRemoteObject;
import java.rmi.RemoteException;
import java.util.HashMap;

public class HotelImpl extends UnicastRemoteObject implements HotelInterface {

    private HashMap<String, Boolean> bookings;

    protected HotelImpl() throws RemoteException {
        bookings = new HashMap<>();
    }

    // Book Room
    public synchronized String bookRoom(String guestName) throws RemoteException {
        if (bookings.containsKey(guestName)) {
            return "Room already booked for " + guestName;
        } else {
            bookings.put(guestName, true);
            return "Room successfully booked for " + guestName;
        }
    }

    // Cancel Booking
    public synchronized String cancelBooking(String guestName) throws RemoteException {
        if (bookings.containsKey(guestName)) {
            bookings.remove(guestName);
            return "Booking cancelled for " + guestName;
        } else {
            return "No booking found for " + guestName;
        }
    }
}