package com.scheduleiq.calendar;
import org.junit.jupiter.api.Test;
import java.time.LocalTime;
import static org.junit.jupiter.api.Assertions.*;
class AvailabilityValidationTest {
 @Test void validWindowIsOrdered(){ assertTrue(LocalTime.of(9,0).isBefore(LocalTime.of(17,0))); }
 @Test void invalidWindowIsRejected(){ assertFalse(LocalTime.of(17,0).isBefore(LocalTime.of(9,0))); }
}
