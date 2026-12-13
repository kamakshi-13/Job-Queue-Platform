package com.scheduleiq.calendar;
import java.time.LocalTime;
import java.util.*;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.*;
@RestController
@RequestMapping("/availability")
public class AvailabilityController {
 private final JdbcTemplate jdbc;
 public AvailabilityController(JdbcTemplate jdbc){this.jdbc=jdbc;}
 public record AvailabilityRequest(String userId, int dayOfWeek, LocalTime startTime, LocalTime endTime) {}
 @PostMapping public Map<String,Object> create(@RequestBody AvailabilityRequest r){
  if(r.dayOfWeek()<1 || r.dayOfWeek()>7 || !r.startTime().isBefore(r.endTime())) throw new IllegalArgumentException("Invalid availability window");
  jdbc.update("INSERT INTO calendar_availability(user_id,day_of_week,start_time,end_time) VALUES (?,?,?,?) ON CONFLICT DO NOTHING",r.userId(),r.dayOfWeek(),r.startTime(),r.endTime());
  return Map.of("saved",true,"userId",r.userId());
 }
 @GetMapping("/{userId}") public List<Map<String,Object>> get(@PathVariable String userId){
  return jdbc.queryForList("SELECT day_of_week,start_time,end_time FROM calendar_availability WHERE user_id=? ORDER BY day_of_week,start_time",userId);
 }
}
