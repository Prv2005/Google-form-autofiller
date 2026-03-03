import 'package:flutter/material.dart';
import 'preview_screen.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final TextEditingController _controller = TextEditingController();
  bool isLoading = false;

  Future<void> generatePrefill() async {
    setState(() => isLoading = true);

    final response = await http.post(
      Uri.parse("http://localhost:8000/generate-prefill"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"form_url": _controller.text}),
    );

    setState(() => isLoading = false);

    if (response.statusCode == 200) {
      final data = jsonDecode(response.body);

      Navigator.push(
        context,
        MaterialPageRoute(
          builder:
              (_) => PreviewScreen(
                answers: data["answers"],
                prefillUrl: data["prefill_url"],
              ),
        ),
      );
    } else {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(const SnackBar(content: Text("Error generating answers")));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Google Form Auto Filler")),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            TextField(
              controller: _controller,
              decoration: const InputDecoration(
                labelText: "Paste Google Form Link",
                border: OutlineInputBorder(),
              ),
            ),
            const SizedBox(height: 20),
            isLoading
                ? const CircularProgressIndicator()
                : ElevatedButton(
                  onPressed: generatePrefill,
                  child: const Text("Generate Answers"),
                ),
          ],
        ),
      ),
    );
  }
}
