import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/user.dart';
import '../models/contact.dart';

class ApiService {
  // Android Emulator → localhost
  static const String baseUrl = "http://10.0.2.2:8000";

  // ================= USERS =================

  static Future<User?> login(String email, String password) async {
    final response = await http.post(
      Uri.parse("$baseUrl/users/login"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "email": email,
        "password": password,
      }),
    );

    if (response.statusCode == 200) {
      return User.fromMap(jsonDecode(response.body));
    }
    return null;
  }

  static Future<void> signup(User user) async {
    await http.post(
      Uri.parse("$baseUrl/users/register"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "name": user.name,
        "email": user.email,
        "password": user.password,
      }),
    );
  }

  // ================= CONTACTS =================

  static Future<List<Contact>> getContacts(int userId) async {
    final response =
        await http.get(Uri.parse("$baseUrl/contacts/$userId"));

    if (response.statusCode == 200) {
      final List data = jsonDecode(response.body);
      return data.map((e) => Contact.fromMap(e)).toList();
    }
    return [];
  }

  static Future<void> addContact(Contact contact) async {
    await http.post(
      Uri.parse("$baseUrl/contacts"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "user_id": contact.userId,
        "name": contact.name,
        "surname": contact.surname,
        "phone": contact.phone,
        "birthdate": contact.birthdate,
        "photo": contact.photo,
      }),
    );
  }

  static Future<void> updateContact(Contact contact) async {
    await http.put(
      Uri.parse("$baseUrl/contacts/${contact.id}"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({
        "user_id": contact.userId,
        "name": contact.name,
        "surname": contact.surname,
        "phone": contact.phone,
        "birthdate": contact.birthdate,
        "photo": contact.photo,
      }),
    );
  }

  static Future<void> deleteContact(int id) async {
    await http.delete(
      Uri.parse("$baseUrl/contacts/$id"),
    );
  }
}
