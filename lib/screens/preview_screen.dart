import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

class PreviewScreen extends StatelessWidget {
  final Map answers;
  final String prefillUrl;

  const PreviewScreen({
    super.key,
    required this.answers,
    required this.prefillUrl,
  });

  Future<void> openForm() async {
    final Uri url = Uri.parse(prefillUrl);

    if (!await launchUrl(url, mode: LaunchMode.externalApplication)) {
      throw Exception("Could not launch form");
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Preview Answers")),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Expanded(
              child: ListView(
                children:
                    answers.entries.map((entry) {
                      return Card(
                        child: ListTile(
                          title: Text(entry.key),
                          subtitle: Text(entry.value.toString()),
                        ),
                      );
                    }).toList(),
              ),
            ),
            const SizedBox(height: 10),
            ElevatedButton(
              onPressed: openForm,
              child: const Text("Open Prefilled Form"),
            ),
          ],
        ),
      ),
    );
  }
}
