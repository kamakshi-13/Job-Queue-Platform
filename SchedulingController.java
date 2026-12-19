package com.scheduleiq.scheduling;
import java.time.*;
import java.util.*;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestClient;
@RestController
@RequestMapping("/")
public class SchedulingController {
 private final JdbcTemplate jdbc;
 private final RestClient ai;
 public SchedulingController(JdbcTemplate jdbc, @Value("${ai.service-url}") String aiUrl){
  this.jdbc=jdbc; this.ai=RestClient.builder().baseUrl(aiUrl).build();
 }
 public record OptimizeRequest(String title,List<String> participants,int durationMinutes,
   LocalDateTime windowStart,LocalDateTime windowEnd,String workingDayStart,String workingDayEnd,
   List<String> preferredHours,String timezone) {}
 public record ConfirmRequest(String title,List<String> participants,LocalDateTime startsAt,LocalDateTime endsAt) {}
 @PostMapping("/optimize") public Map optimize(@RequestBody OptimizeRequest request){
  return ai.post().uri("/optimize").body(request).retrieve().body(Map.class);
 }
 @PostMapping("/confirm") public Map confirm(@RequestBody ConfirmRequest r){
  if(r.startsAt()==null || r.endsAt()==null || !r.startsAt().isBefore(r.endsAt())) throw new IllegalArgumentException("Invalid event time");
  UUID id=UUID.randomUUID();
  jdbc.update("INSERT INTO scheduled_events(id,title,starts_at,ends_at,participants,status) VALUES (?,?,?,?,?::jsonb,'CONFIRMED')",
   id,r.title(),r.startsAt(),r.endsAt(),toJson(r.participants()));
  return Map.of("id",id.toString(),"status","CONFIRMED","title",r.title(),"startsAt",r.startsAt(),"endsAt",r.endsAt());
 }
 @GetMapping("/events") public List<Map<String,Object>> events(){ return jdbc.queryForList("SELECT id,title,starts_at,ends_at,participants,status,created_at FROM scheduled_events ORDER BY starts_at DESC LIMIT 100"); }
 private String toJson(List<String> values){ return values==null?"[]":values.stream().map(v->"\""+v.replace("\\","\\\\").replace("\"","\\\"")+"\"").collect(java.util.stream.Collectors.joining(",","[","]")); }
}
